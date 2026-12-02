"""Runs the cross-domain check with Claude as the judge, through the Claude Code command line.

Each check is a new Claude session with no tools, no project files, and no memory.
It gets only the messages the pipeline would send to any judge, so it never sees
the answer keys. It uses the Claude Code sign-in on this computer, not a key.

This is a separate run from the Gemini one. Its results go to results_claude/.

Usage, from the repo root: app/.venv/bin/python analysis/patient_claude_run.py [runs]
"""

import asyncio
import json
import os
import sys
import tempfile
from types import SimpleNamespace

os.environ["ANALYSIS_PROVIDER"] = "claude_cli"

import patient_benchmark as patient  # noqa: E402  (sets the import paths)
import run_eval  # noqa: E402
import score as scorer  # noqa: E402
from workbench import providers  # noqa: E402

MODEL, EFFORT = "claude-opus-5-5", "medium"
EMPTY = tempfile.mkdtemp(prefix="judge-")


async def ask(model, messages, effort, schema, timeout):
    system = "\n\n".join(m["content"] for m in messages if m["role"] == "system")
    rest = [m for m in messages if m["role"] != "system"]
    if len(rest) != 1 or rest[0]["role"] != "user":
        raise RuntimeError("Expected one user message.")
    process = await asyncio.create_subprocess_exec(
        "claude", "-p", "--safe-mode", "--tools", "", "--strict-mcp-config", "--disable-slash-commands",
        "--no-session-persistence", "--model", model, "--effort", effort or EFFORT, "--system-prompt", system,
        "--output-format", "json", "--json-schema", json.dumps(schema),
        cwd=EMPTY, stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE,
    )  # fmt: skip
    try:
        out, err = await asyncio.wait_for(process.communicate(rest[0]["content"].encode()), timeout)
    except TimeoutError:
        process.kill()
        raise providers.ProviderError("timeout", "Claude took too long.", "timeout") from None
    try:
        answer = json.loads(out)
    except json.JSONDecodeError:
        raise providers.ProviderError("error", "Claude Code gave no JSON.", err.decode()[:200]) from None
    if answer.get("is_error") or answer.get("structured_output") is None:
        raise providers.ProviderError("error", "The Claude call failed.", str(answer.get("result"))[:200])
    if model not in answer["modelUsage"]:
        raise providers.ProviderError("error", "Another model answered.", str(list(answer["modelUsage"])))
    used = answer["modelUsage"][model]
    thinking = used.get("thinkingTokens", 0)
    tokens_in = used["inputTokens"] + used["cacheReadInputTokens"] + used["cacheCreationInputTokens"]
    usage = providers.Usage(tokens_in, used["cacheReadInputTokens"], used["outputTokens"] - thinking, thinking)
    return json.dumps(answer["structured_output"]), usage


class ClaudeProvider:
    name, ready = "claude_cli", True

    async def complete(self, model, messages, reasoning_effort, max_tokens, response_format, timeout):
        text, usage = await ask(model, messages, reasoning_effort, response_format["json_schema"]["schema"], timeout)
        return providers.Completion(text=text, model=model, usage=usage, finish_reason="stop")

    async def aclose(self):
        return None


class ClaudeClient:
    """Stands in for the openai client that the baseline calls directly."""

    def __init__(self, **_):
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self.create))

    async def create(self, *, model, messages, response_format, timeout, reasoning_effort=None, **_):
        import httpx2
        import openai

        try:
            text, usage = await ask(model, messages, reasoning_effort, response_format["json_schema"]["schema"], timeout)
        except providers.ProviderError as error:
            print("  baseline call failed:", error.detail)
            raise openai.APIConnectionError(request=httpx2.Request("POST", "http://localhost")) from None
        total = usage.output_tokens + usage.reasoning_tokens
        return SimpleNamespace(
            model=model,
            usage=SimpleNamespace(
                prompt_tokens=usage.input_tokens, completion_tokens=total, total_tokens=usage.input_tokens + total,
                prompt_tokens_details=None, completion_tokens_details=SimpleNamespace(reasoning_tokens=usage.reasoning_tokens),
            ),
            choices=[SimpleNamespace(message=SimpleNamespace(content=text))],
        )  # fmt: skip

    async def close(self):
        return None


def main() -> int:
    import openai

    openai.AsyncOpenAI = ClaudeClient
    providers.build = lambda *_args, **_kwargs: ClaudeProvider()
    run_eval.keys.require = lambda _name: "unused"
    run_eval.CONFIG["providers"]["claude_cli"] = {
        "base_url": "http://127.0.0.1:9/v1", "key": "unused", "main_model": MODEL, "alt_model": MODEL,
        "default_effort": EFFORT, "efforts": ["low", "high"],
    }  # fmt: skip
    runs = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    run_eval.CONFIG["runs"] = scorer.CONFIG["runs"] = runs
    run_eval.BENCH = patient.PATHS.out
    run_eval.RUNS_DIR = patient.RUNS_DIR / "claude"
    run_eval.RESULTS = patient.RESULTS = patient.PATHS.out / "results_claude"
    run_eval.RUNS_DIR.mkdir(parents=True, exist_ok=True)
    asyncio.run(run_eval.main(patient.EXPERIMENTS))
    # score() writes a plain tables.md. The saved one also has a note on the judge and its limits.
    return patient.score()


if __name__ == "__main__":
    sys.exit(main())
