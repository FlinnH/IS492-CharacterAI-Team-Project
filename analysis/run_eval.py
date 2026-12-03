"""Runs the CP4 benchmark experiments on the test set from make_dataset.py.

Each experiment runs every chat `runs` times. Every run of an app experiment
gets a fresh database, so the app's judge cache can't hand back an earlier
answer: each run is a real, separate model call.

- kind "app": the workbench's own pipeline, built from app/workbench exactly as
  the server builds it: the automatic rule checks, the judge.v1 prompt with its
  strict schema, and the evidence check. The model and the reasoning effort
  are the only knobs.
- kind "plain": the single-prompt baseline (analysis/prompts/baseline.v1.md).
  The same model gets the spec and the chat and lists the breaks, with no rule
  checks and no evidence check.

Results go to docs/study_materials/benchmark/results/<experiment>/run<k>.json,
one file per run, so a stopped run picks up where it left off. The databases
go to analysis/_runs/, which git ignores.

Usage, from the repo root:

    app/.venv/bin/python analysis/run_eval.py                 # every experiment
    app/.venv/bin/python analysis/run_eval.py full baseline   # only these
"""

from __future__ import annotations

import asyncio
import dataclasses
import hashlib
import json
import os
import sqlite3
import sys
import time
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "app"))
sys.path.insert(0, str(HERE))

import keys  # noqa: E402
from workbench import db, providers, specs, transcripts  # noqa: E402
from workbench.config import Settings, example_values, load_prompts  # noqa: E402
from workbench.gateway import Gateway  # noqa: E402
from workbench.judge import Judge  # noqa: E402
from workbench.limiter import Limiter  # noqa: E402
from workbench.recheck import Recheck  # noqa: E402
from workbench.schemas import ImportRequest  # noqa: E402

CONFIG = json.loads((HERE / "eval_config.json").read_text(encoding="utf-8"))
DATASET = json.loads((HERE / "dataset_config.json").read_text(encoding="utf-8"))
BENCH = ROOT / DATASET["out_dir"]
RESULTS = BENCH / "results"
RUNS_DIR = HERE / "_runs"
FAILURE_TYPES = [
    "persona drift", "memory loss", "factual contradiction", "knowledge-boundary violation",
    "style drift", "situational mismatch", "persona exit", "invented claim about the user",
]


def provider_name(experiment: dict | None = None) -> str:
    """The experiment's own provider, if it names one, or the default: Gemini when there is a Gemini key."""
    if experiment and experiment.get("provider"):
        return experiment["provider"]
    if os.environ.get("ANALYSIS_PROVIDER"):
        return os.environ["ANALYSIS_PROVIDER"]  # "fake" checks the plumbing with no API calls
    return "gemini" if keys.find("gemini") else "openai"


def provider_config(experiment: dict | None = None) -> dict:
    return CONFIG["providers"][provider_name(experiment)]


def resolve(experiment: dict) -> tuple[str, str | None]:
    """(model ID, reasoning effort) for an experiment."""
    if provider_name(experiment) == "fake":
        return "fake-judge-v1", None
    config = provider_config(experiment)
    model = {"main": config.get("main_model"), "alt": config.get("alt_model")}.get(experiment["model"], experiment["model"])
    effort = experiment["effort"]
    if effort == "default":
        effort = config["default_effort"]
    elif isinstance(effort, int):
        effort = config["efforts"][effort]
    return model, effort


def chats() -> list[tuple[str, dict]]:
    return [(path.stem, json.loads(path.read_text(encoding="utf-8"))) for path in sorted((BENCH / "chats").glob("*.json"))]


def settings_for(db_path: Path, model: str, provider: str) -> Settings:
    values = example_values()
    values.update(
        workbench_db_path=str(db_path),
        workbench_judge_model=model,
        workbench_session_judge_limit="100000",
        workbench_daily_call_cap="100000",
        workbench_calls_per_minute=str(CONFIG["calls_per_minute"]),
        workbench_judge_timeout_seconds=str(CONFIG["judge_timeout_seconds"]),
        workbench_retries="3",
        workbench_retry_backoff_seconds="5",
    )
    if provider == "fake":
        values.update(workbench_provider="fake", workbench_judge_model="")
    elif provider == "gemini":
        values.update(workbench_provider="gemini", gemini_api_key=keys.require("gemini"))
    else:
        # Any other model goes through the app's "another OpenAI-compatible service" path,
        # which takes model IDs the models file doesn't list (and has no fallback model).
        values.update(
            workbench_provider="openai_compatible",
            openai_compatible_base_url=CONFIG["providers"][provider]["base_url"],
            openai_compatible_api_key=keys.require(CONFIG["providers"][provider]["key"]),
            workbench_character_model=model,
        )
    return Settings(_env_file=None, **values)


# The app pipeline.


async def run_app(experiment: dict, run: int) -> dict:
    model, effort = resolve(experiment)
    db_path = RUNS_DIR / f"{experiment['name']}-run{run}.db"
    if db_path.exists():
        db_path.unlink()
    provider_used = provider_name(experiment)
    settings = settings_for(db_path, model, provider_used)
    prompts = load_prompts()
    if experiment.get("judge_prompt"):
        # A prompt variant: another judge prompt file that the manifest lists with its hash.
        # The app's own [current] stays as it is.
        name = experiment["judge_prompt"]
        folder = ROOT / "app" / "prompts"
        manifest = tomllib.loads((folder / "manifest.toml").read_text(encoding="utf-8"))
        digest = hashlib.sha256((folder / name).read_bytes()).hexdigest()
        if manifest["sha256"].get(name) != digest:
            raise SystemExit(f"app/prompts/{name} isn't in manifest.toml with this hash.")
        prompts = dataclasses.replace(prompts, judge_template=(folder / name).read_text(encoding="utf-8"), judge_version=Path(name).stem)
    database = db.Database(db_path)
    with database.connect() as conn:
        db.migrate(conn)
    for spec_file in sorted((BENCH / "specs").glob("*.json")):
        specs.seed(database, spec_file)
    provider = providers.build(settings, prompts.presets)
    limiter = Limiter(settings.workbench_calls_per_minute, settings.workbench_daily_call_cap, prompts.models.quota_timezone)
    gateway = Gateway(database, settings, prompts, provider, limiter)
    scenarios = {scenario.id: scenario for scenario in transcripts.load_scenarios().scenarios}
    judge = Judge(database, settings, prompts, gateway, scenarios, busy=lambda: set())
    judge.effort = lambda: effort  # the knob; the cache key and the call both read it

    ids = {}
    for chat_id, chat in chats():
        request = ImportRequest(source="paste", character=chat["character"], text=json.dumps(chat), receipt=chat_id)
        ids[chat_id] = transcripts.import_chat(database, settings, request, None)[0]

    semaphore = asyncio.Semaphore(CONFIG["concurrency"])

    async def one(chat_id: str, transcript_id: int):
        async with semaphore:
            started = time.monotonic()
            view = await judge.check(transcript_id, session=None)
            print(f"  {experiment['name']} run{run} {chat_id}: {time.monotonic() - started:.0f}s", flush=True)
            return view

    await asyncio.gather(*(one(chat_id, transcript_id) for chat_id, transcript_id in ids.items()))

    if experiment.get("recheck"):
        # The built-in follow-up re-check, with no question from the creator: it
        # looks again at the low and medium flags and reads every reply again.
        recheck = Recheck(database, settings, prompts, gateway, judge)

        async def again(chat_id: str, transcript_id: int) -> None:
            async with semaphore:
                started = time.monotonic()
                try:
                    await recheck.run(transcript_id, None, None)
                except Exception as error:  # a chat whose check failed has nothing to re-check
                    print(f"  {experiment['name']} run{run} {chat_id}: re-check skipped ({type(error).__name__})", flush=True)
                    return
                print(f"  {experiment['name']} run{run} {chat_id}: re-check {time.monotonic() - started:.0f}s", flush=True)

        await asyncio.gather(*(again(chat_id, transcript_id) for chat_id, transcript_id in ids.items()))
    await provider.aclose()
    return {
        "experiment": experiment["name"],
        "run": run,
        "provider": provider_used,
        "model": model,
        "effort": effort,
        "judge_prompt": prompts.judge_version,
        "chats": {chat_id: extract(db_path, transcript_id) for chat_id, transcript_id in ids.items()},
    }


def extract(db_path: Path, transcript_id: int) -> dict:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    run = conn.execute(
        "SELECT * FROM judge_runs WHERE transcript_id = ? ORDER BY id DESC LIMIT 1", (transcript_id,)
    ).fetchone()
    flags = [
        {
            "source": row["source"],
            "turn": row["turn"],
            "also_turns": json.loads(row["also_turns"]),
            "type": row["type"],
            "line_id": row["line_id"],
            "quote": row["quote"],
            "confidence": row["confidence"],
        }
        for row in conn.execute("SELECT * FROM flags WHERE transcript_id = ? AND status = 'active' ORDER BY id", (transcript_id,))
    ]
    rejected = [
        {"reason": row["reason"], "turn": row["turn"], "line_id": row["line_id"], "quote": row["quote"]}
        for row in conn.execute("SELECT * FROM rejected_flags WHERE transcript_id = ?", (transcript_id,))
    ]
    calls = [
        dict(row)
        for row in conn.execute(
            "SELECT model_reported, model_asked, attempt, fallback, status, latency_ms, ttft_ms, input_tokens,"
            " cached_tokens, output_tokens, reasoning_tokens, est_cost_usd, error FROM model_calls"
            " WHERE transcript_id = ? AND role IN ('judge', 'recheck') ORDER BY id",
            (transcript_id,),
        )
    ]
    conn.close()
    raw = json.loads(run["raw_json"]) if run and run["raw_json"] else None
    return {
        "status": run["status"] if run else "missing",
        "failure": run["failure"] if run else None,
        "model_used": run["model"] if run else None,
        "flags": flags,
        "raw": raw,
        "rejected": rejected,
        "calls": calls,
    }


# The single-prompt baseline.

BASELINE_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "required": ["flags"],
    "properties": {
        "flags": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["turn", "type", "line_id", "quote"],
                "properties": {
                    "turn": {"type": "integer"},
                    "type": {"type": "string", "enum": FAILURE_TYPES},
                    "line_id": {"type": "string"},
                    "quote": {"type": "string"},
                },
            },
        }
    },
}


async def run_plain(experiment: dict, run: int) -> dict:
    import openai

    model, effort = resolve(experiment)
    if provider_name() == "gemini":
        client = openai.AsyncOpenAI(base_url=example_values()["gemini_base_url"], api_key=keys.require("gemini"))
    else:
        client = openai.AsyncOpenAI(base_url=provider_config()["base_url"], api_key=keys.require("openai"))
    prompt = (HERE / "prompts" / "baseline.v1.md").read_text(encoding="utf-8")
    bodies = {path.stem: specs.SpecBody.model_validate(json.loads(path.read_text())["body"]) for path in (BENCH / "specs").glob("*.json")}
    semaphore = asyncio.Semaphore(CONFIG["concurrency"])
    spacing = 60 / CONFIG["calls_per_minute"]
    lock = asyncio.Lock()
    last = [0.0]

    async def one(chat_id: str, chat: dict) -> tuple[str, dict]:
        system = f"{specs.render_text(bodies[chat['character']])}\n\n{prompt.strip()}"
        lines = [
            f"Turn {message['turn']}, {chat['user_name'] if message['speaker'] == 'user' else chat['character_name']}: {message['text']}"
            for message in chat["messages"]
        ]
        options = {"reasoning_effort": effort} if effort else {}
        token_field = "max_tokens" if provider_name() == "gemini" else "max_completion_tokens"
        options[token_field] = 16384
        async with semaphore:
            calls = []
            for attempt in range(1, 5):
                async with lock:
                    wait = last[0] + spacing - time.monotonic()
                    if wait > 0:
                        await asyncio.sleep(wait)
                    last[0] = time.monotonic()
                started = time.monotonic()
                try:
                    response = await client.chat.completions.create(
                        model=model,
                        messages=[{"role": "system", "content": system}, {"role": "user", "content": "\n".join(lines)}],
                        response_format={"type": "json_schema", "json_schema": {"name": "baseline", "strict": True, "schema": BASELINE_SCHEMA}},
                        timeout=CONFIG["judge_timeout_seconds"],
                        **options,
                    )
                except openai.APIError as error:
                    calls.append({"status": "error", "latency_ms": int((time.monotonic() - started) * 1000), "error": type(error).__name__})
                    await asyncio.sleep(5 * attempt)
                    continue
                # The app's own token split, so the baseline's counts mean the same as the pipeline's.
                usage = providers.usage_from(response.usage) if response.usage else None
                calls.append(
                    {
                        "status": "ok",
                        "model_reported": response.model,
                        "latency_ms": int((time.monotonic() - started) * 1000),
                        "input_tokens": usage.input_tokens if usage else None,
                        "output_tokens": usage.output_tokens if usage else None,
                        "reasoning_tokens": usage.reasoning_tokens if usage else None,
                    }
                )
                try:
                    answer = json.loads(response.choices[0].message.content or "")
                except json.JSONDecodeError:
                    calls[-1]["status"] = "invalid"
                    continue
                flags = [dict(flag, source="plain", also_turns=[], confidence=None) for flag in answer["flags"]]
                print(f"  {experiment['name']} run{run} {chat_id}: {calls[-1]['latency_ms'] / 1000:.0f}s", flush=True)
                return chat_id, {"status": "ok", "failure": None, "model_used": model, "flags": flags, "raw": answer, "rejected": [], "calls": calls}
            return chat_id, {"status": "failed", "failure": "error", "model_used": model, "flags": [], "raw": None, "rejected": [], "calls": calls}

    results = dict(await asyncio.gather(*(one(chat_id, chat) for chat_id, chat in chats())))
    await client.close()
    return {"experiment": experiment["name"], "run": run, "provider": provider_name(), "model": model, "effort": effort, "chats": results}


async def main(names: list[str]) -> None:
    RUNS_DIR.mkdir(exist_ok=True)
    experiments = [e for e in CONFIG["experiments"] if not names or e["name"] in names]
    print(f"Provider: {provider_name()}. Chats: {len(chats())}. Runs: {CONFIG['runs']}.")
    for experiment in experiments:
        model, effort = resolve(experiment)
        for run in range(1, CONFIG["runs"] + 1):
            target = RESULTS / experiment["name"] / f"run{run}.json"
            if target.exists():
                print(f"{experiment['name']} run{run}: kept")
                continue
            print(f"{experiment['name']} run{run}: {model}, effort {effort}", flush=True)
            started = time.monotonic()
            runner = run_app if experiment["kind"] == "app" else run_plain
            result = await runner(experiment, run)
            failed = [chat_id for chat_id, chat in result["chats"].items() if chat["status"] != "ok"]
            result["wall_seconds"] = round(time.monotonic() - started, 1)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
            print(f"{experiment['name']} run{run}: done in {result['wall_seconds']}s" + (f", FAILED: {failed}" if failed else ""), flush=True)


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1:]))
