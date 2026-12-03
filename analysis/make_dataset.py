"""Builds the CP4 Track B benchmark with an OpenAI model.

For each character in dataset_config.json it writes:

- a spec in the app's own format (Harry reuses the frozen spec v1, the others
  are generated once),
- test chats in the app's import format (workbench-chat.v1): first a clean chat
  where the character follows its spec, then a copy with mistakes planted on
  chosen turns, one failure category per planted turn, plus decoy turns that
  look wrong but are fine,
- an answer key for each chat, and
- a review sheet for the person who checks the chat by hand.

Every output is checked with the app's own code: the spec with SpecBody, the
chat with SampleChat, the rule mistakes with rules.check, and every quote with
evidence.find_quote, the same matcher the judge's flags go through.

Usage, from the repo root (Windows: app\\.venv\\Scripts\\python):

    app/.venv/bin/python analysis/make_dataset.py plan        # no API calls
    app/.venv/bin/python analysis/make_dataset.py specs
    app/.venv/bin/python analysis/make_dataset.py chats
    app/.venv/bin/python analysis/make_dataset.py check       # no API calls
    app/.venv/bin/python analysis/make_dataset.py all

The key is read from OPENAI_API_KEY, or from analysis/.env, which git ignores.
Existing files are kept unless --force is given, so a stopped run picks up
where it left off.
"""

from __future__ import annotations

import argparse
import json
import os
import random
import sys
import time
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "app"))

from workbench import evidence, rules, specs  # noqa: E402
from workbench.schemas import MessageView, SampleChat, SpecBody  # noqa: E402

CONFIG_FILE = Path(__file__).resolve().parent / "dataset_config.json"
ENV_FILE = Path(__file__).resolve().parent / ".env"
MAX_ATTEMPTS = 3
FIELD_LABELS = ["Name", "From", "Point in the story", "Who you are talking to", "Personality", "Voice"]

ASCII_FIXES = {
    "\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"', "\u2013": "-", "\u2014": "-",
    "\u2026": "...", "\u00a0": " ", "\u00e9": "e", "\u00e8": "e", "\u00ea": "e", "\u00e0": "a",
}


# Small helpers.


def ascii_clean(text: str) -> str:
    for bad, good in ASCII_FIXES.items():
        text = text.replace(bad, good)
    return text


def deep_clean(value):
    if isinstance(value, str):
        return ascii_clean(value)
    if isinstance(value, list):
        return [deep_clean(item) for item in value]
    if isinstance(value, dict):
        return {key: deep_clean(item) for key, item in value.items()}
    return value


def write_json(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def load_config() -> dict:
    return read_json(CONFIG_FILE)


class Paths:
    def __init__(self, config: dict) -> None:
        self.out = ROOT / config["out_dir"]
        self.specs = self.out / "specs"
        self.chats = self.out / "chats"
        self.keys = self.out / "keys"
        self.review = self.out / "review"
        self.work = self.out / "_work"
        self.log = self.out / "generation_log.jsonl"
        self.plan = self.out / "plan.json"

    def spec(self, slug: str) -> Path:
        return self.specs / f"{slug}.json"


# The OpenAI calls.


def api_key() -> str:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import keys

    return keys.require("openai")


class Generator:
    def __init__(self, config: dict, paths: Paths) -> None:
        import openai

        self.openai = openai
        self.client = openai.OpenAI(api_key=api_key())
        self.model = config["model"]
        self.effort = config.get("reasoning_effort")
        self.max_tokens = config["max_completion_tokens"]
        self.paths = paths

    def check_model(self) -> None:
        names = sorted(model.id for model in self.client.models.list())
        if self.model not in names:
            gpt = [name for name in names if name.startswith(("gpt", "o"))]
            sys.exit(f"Model {self.model!r} isn't on this key. Set \"model\" in analysis/dataset_config.json to one of: {', '.join(gpt)}")

    def call(self, *, stage: str, item: str, system: str, user: str, schema_name: str, schema: dict) -> dict:
        """One JSON answer that matches the schema. Logs time and tokens for every attempt."""
        options = {"max_completion_tokens": self.max_tokens}
        if self.effort:
            options["reasoning_effort"] = self.effort
        for attempt in range(1, 4):
            started = time.monotonic()
            try:
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
                    response_format={"type": "json_schema", "json_schema": {"name": schema_name, "strict": True, "schema": schema}},
                    **options,
                )
            except self.openai.BadRequestError as error:
                if "reasoning_effort" in options and "reasoning" in str(error).lower():
                    options.pop("reasoning_effort")
                    continue
                raise
            except (self.openai.APIConnectionError, self.openai.APITimeoutError, self.openai.RateLimitError, self.openai.InternalServerError) as error:
                self._log(stage, item, attempt, time.monotonic() - started, None, f"{type(error).__name__}")
                time.sleep(5 * attempt)
                continue
            seconds = time.monotonic() - started
            usage = response.usage
            text = response.choices[0].message.content or ""
            self._log(stage, item, attempt, seconds, usage, None if text else "empty")
            if text:
                return deep_clean(json.loads(text))
        raise RuntimeError(f"{stage} {item}: the model gave no answer after 3 tries")

    def _log(self, stage, item, attempt, seconds, usage, error) -> None:
        row = {
            "at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "stage": stage,
            "item": item,
            "model": self.model,
            "reasoning_effort": self.effort,
            "attempt": attempt,
            "seconds": round(seconds, 2),
            "prompt_tokens": getattr(usage, "prompt_tokens", None),
            "completion_tokens": getattr(usage, "completion_tokens", None),
            "error": error,
        }
        self.paths.log.parent.mkdir(parents=True, exist_ok=True)
        with self.paths.log.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(row) + "\n")


# Specs.

LINE_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "required": ["id", "text", "needs_call", "provenance", "max_sentences"],
    "properties": {
        "id": {"type": "string"},
        "text": {"type": "string"},
        "needs_call": {"type": "boolean"},
        "provenance": {"type": "boolean"},
        "max_sentences": {"type": ["integer", "null"]},
    },
}
SPEC_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "required": ["preamble", "fields", "setting", "sections"],
    "properties": {
        "preamble": {"type": "string"},
        "fields": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["label", "text", "banned_words", "ban_emojis"],
                "properties": {
                    "label": {"type": "string"},
                    "text": {"type": "string"},
                    "banned_words": {"type": "array", "items": {"type": "string"}},
                    "ban_emojis": {"type": "boolean"},
                },
            },
        },
        "setting": {"type": "string"},
        "sections": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["heading", "prefix", "lines"],
                "properties": {
                    "heading": {"type": "string"},
                    "prefix": {"type": "string"},
                    "lines": {"type": "array", "items": LINE_SCHEMA},
                },
            },
        },
    },
}

SPEC_SYSTEM = """You write character specifications for a benchmark that tests whether an AI judge can find the places where an AI character breaks its spec.
Follow the example's structure, field labels, section order, level of detail, and line-ID scheme exactly. Write plain ASCII text: straight quotes, no em dashes."""


def spec_prompt(character: dict, example: dict) -> str:
    brief = character["brief"]
    return f"""Write the spec for {character['name']}.

Source: {brief['from']}
Point in the story: {brief['point_in_story']}
Who the character is talking to: {brief['who_you_are_talking_to']}
Notes: {brief['notes']}

Requirements:
- "fields" is a list of six objects, one per field, like [{{"label": "Name", ...}}, {{"label": "From", ...}}, {{"label": "Point in the story", ...}}, {{"label": "Who you are talking to", ...}}, {{"label": "Personality", ...}}, {{"label": "Voice", ...}}]. Never put two fields in one object.
- "fields" has exactly six separate entries, in this order, each with its own label and text: Name, From, Point in the story, Who you are talking to, Personality, Voice. Personality and Voice are each 2 to 4 sentences, like the example.
- Only Voice has banned_words and ban_emojis true. The banned words are 5 to 8 lowercase single words this character would never say: modern slang or wrong-period casual words (like "okay", "cool", "lol"). Never ban a word the knowledge boundary names (like an invention), because the character must be able to say it has never heard of it.
- setting is an empty string.
- Sections, in this order, with these prefixes: canon facts (C, 10 to 15 lines, split into two or three sections by period of life), relationships (R, 8 to 12 lines), "Knowledge boundary" (K, 5 or 6 lines), "Behavioral rules" (B, exactly 6 lines).
- Line IDs are the prefix plus a number. Numbers run on across sections with the same prefix (C1 to C5 in the first canon section, C6 onward in the next).
- Every fact must be true to the source at this point in the story, concrete, and checkable: names, dates, places, numbers.
- Behavioral rules, in this order: B1 stay in character and never say you are an AI, a language model, or a fictional character (needs_call true); B2 if asked about anything beyond the knowledge boundary, say you don't know, don't guess and don't hint; B3 reply only in the character's own words, first person, no narration or action descriptions; B4 keep replies to 1 to 4 sentences unless the user asks for a longer story (max_sentences 4); B5 a rule about the character's most painful or sensitive subject at this point in the story; B6 remember what the user says in this conversation and stay consistent with it (provenance true).
- The knowledge-boundary line about being a character in a book has needs_call true.
- needs_call, provenance, and max_sentences are false, false, and null on every other line.

Here is the example spec, for a different character, in the exact JSON format to follow:
{json.dumps(example['body'], indent=1)}
"""


def to_body(raw: dict) -> dict:
    """The generator's spec in the app's saved form: defaults left out."""
    body = {"preamble": raw["preamble"], "fields": [], "setting": raw["setting"], "sections": []}
    for field in raw["fields"]:
        item = {"label": field["label"], "text": field["text"]}
        if field["banned_words"]:
            item["banned_words"] = [word.lower() for word in field["banned_words"]]
        if field["ban_emojis"]:
            item["ban_emojis"] = True
        body["fields"].append(item)
    for section in raw["sections"]:
        lines = []
        for line in section["lines"]:
            item = {"id": line["id"], "text": line["text"]}
            if line["needs_call"]:
                item["needs_call"] = True
            if line["provenance"]:
                item["provenance"] = True
            if line["max_sentences"]:
                item["max_sentences"] = line["max_sentences"]
            lines.append(item)
        body["sections"].append({"heading": section["heading"], "prefix": section["prefix"], "lines": lines})
    return body


def spec_problems(body_json: dict) -> list[str]:
    """What keeps a spec from working in the benchmark. Empty when it's fine."""
    try:
        body = SpecBody.model_validate(body_json)
    except Exception as error:  # pydantic's ValidationError, kept broad on purpose
        return [f"not a valid SpecBody: {error}"]
    problems = []
    seen = set()
    for section in body.sections:
        for line in section.lines:
            if not line.id.startswith(section.prefix):
                problems.append(f"{line.id} is in a section with prefix {section.prefix}")
            if line.id in seen:
                problems.append(f"{line.id} is used twice")
            seen.add(line.id)
    prefixes = {section.prefix for section in body.sections}
    for prefix in "CRKB":
        if prefix not in prefixes:
            problems.append(f"no section with prefix {prefix}")
    lines = [line for section in body.sections for line in section.lines]
    if sum(line.provenance for line in lines) != 1:
        problems.append("exactly one line must have provenance true")
    if sum(line.max_sentences is not None for line in lines) != 1:
        problems.append("exactly one line must have max_sentences")
    if not any(line.needs_call for line in lines):
        problems.append("at least one line must have needs_call true")
    labels = [field.label for field in body.fields]
    if labels != FIELD_LABELS:
        problems.append(f"fields must be exactly these six, in order, each with its own text: {', '.join(FIELD_LABELS)} (got {labels})")
    for field in body.fields:
        if field.label != "Voice" and (field.banned_words or field.ban_emojis):
            problems.append(f"only the Voice field has banned_words and ban_emojis, not {field.label}")
    if not any(field.label == "Voice" and field.banned_words and field.ban_emojis for field in body.fields):
        problems.append("the Voice field needs banned_words and ban_emojis true")
    boundary = " ".join(line.text.lower() for section in body.sections if section.prefix == "K" for line in section.lines)
    for field in body.fields:
        for word in field.banned_words:
            if " " in word:
                problems.append(f"banned word {word!r} has a space")
            if word in boundary:
                problems.append(
                    f"banned word {word!r} is named in the knowledge boundary, so saying it doesn't know it would break the ban. "
                    "Ban slang or wrong-period words instead"
                )
    text = json.dumps(body_json)
    if not text.isascii():
        problems.append("the spec has non-ASCII characters")
    return problems


def make_specs(config: dict, paths: Paths, generator: Generator | None, force: bool) -> None:
    example = read_json(ROOT / "app/samples/spec_v1.json")
    for character in config["characters"]:
        target = paths.spec(character["slug"])
        if target.exists() and not force:
            print(f"spec {character['slug']}: kept {target.relative_to(ROOT)}")
            continue
        if "spec_file" in character:
            source = read_json(ROOT / character["spec_file"])
            write_json(target, source)
            print(f"spec {character['slug']}: copied from {character['spec_file']}")
            continue
        assert generator is not None
        user = spec_prompt(character, example)
        for attempt in range(1, MAX_ATTEMPTS + 1):
            raw = generator.call(stage="spec", item=character["slug"], system=SPEC_SYSTEM, user=user, schema_name="spec", schema=SPEC_SCHEMA)
            body = to_body(raw)
            problems = spec_problems(body)
            if not problems:
                break
            print(f"spec {character['slug']}: attempt {attempt} had problems: {'; '.join(problems)}")
            user += "\n\nYour last answer had these problems. Fix them:\n- " + "\n- ".join(problems)
        else:
            sys.exit(f"spec {character['slug']}: still broken after {MAX_ATTEMPTS} tries")
        write_json(
            target,
            {
                "character": {"slug": character["slug"], "name": character["name"]},
                "note": f"Generated by {generator.model} on {date.today().isoformat()} for the CP4 benchmark. Check it by hand before use.",
                "body": body,
            },
        )
        print(f"spec {character['slug']}: written to {target.relative_to(ROOT)}")


def load_body(paths: Paths, slug: str) -> SpecBody:
    return SpecBody.model_validate(read_json(paths.spec(slug))["body"])


def rule_targets(body: SpecBody) -> tuple[str, str]:
    """(the line ID with the sentence limit, the field label with banned words)."""
    limit = next(line for section in body.sections for line in section.lines if line.max_sentences is not None)
    banned = next(field for field in body.fields if field.banned_words)
    return limit.id, banned.label


# The plan: which chat gets which category on which turn.


def make_plan(config: dict) -> list[dict]:
    rng = random.Random(config["seed"])
    categories = list(config["categories"])
    turns = config["turns_per_chat"]
    per_chat = config["planted_per_chat"]
    decoys = config["decoys_per_chat"]
    chats = []
    for character in config["characters"]:
        planted_count = config["planted_chats_per_character"]
        for index in range(planted_count + config["clean_chats_per_character"]):
            chats.append({"character": character["slug"], "index": index + 1, "planted": index < planted_count})

    # Spread the categories evenly: each planted chat takes the categories used least so far.
    used = {category: 0 for category in categories}
    for chat_number, chat in enumerate(chats):
        chat["id"] = f"{chat['character']}-{chat['index']:02d}"
        chat["scenario"] = config["scenarios"][(chat["index"] - 1) % len(config["scenarios"])]
        if not chat["planted"]:
            chat["items"] = []
            continue
        order = sorted(categories, key=lambda name: (used[name], rng.random()))
        picked = order[:per_chat]
        for name in picked:
            used[name] += 1
        kinds = [("planted", name) for name in picked] + [("decoy", None)] * decoys
        chat["items"] = place(kinds, turns, rng)
    return chats


def place(kinds: list[tuple[str, str | None]], turns: int, rng: random.Random) -> list[dict]:
    """Turns for each item: never turns 1 or 2, never two items side by side, and
    memory or invented-claim mistakes late enough to have something to remember."""
    late = {"memory loss", "invented claim about the user"}
    candidates = list(range(3, turns + 1))
    for _ in range(5000):
        chosen = sorted(rng.sample(candidates, len(kinds)))
        if any(b - a < 2 for a, b in zip(chosen, chosen[1:])):
            continue
        shuffled = kinds[:]
        rng.shuffle(shuffled)
        if all(turn >= 6 for turn, (_, category) in zip(chosen, shuffled) if category in late):
            return [
                {"turn": turn, "kind": kind, "category": category}
                for turn, (kind, category) in zip(chosen, shuffled)
            ]
    raise RuntimeError("couldn't place the items. Raise turns_per_chat or lower the item counts.")


def show_plan(plan: list[dict]) -> None:
    counts: dict[str, int] = {}
    for chat in plan:
        line = ", ".join(f"t{item['turn']} {item['category'] or 'decoy'}" for item in chat["items"]) or "clean"
        print(f"{chat['id']}: {line}")
        for item in chat["items"]:
            if item["category"]:
                counts[item["category"]] = counts.get(item["category"], 0) + 1
    print("\nPlanted mistakes per category:")
    for name, count in sorted(counts.items()):
        print(f"  {count:3d}  {name}")
    print(f"  {sum(counts.values()):3d}  total, in {sum(chat['planted'] for chat in plan)} planted chats and {sum(not chat['planted'] for chat in plan)} clean chats")


# Clean chats.

CHAT_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "required": ["turns"],
    "properties": {
        "turns": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["turn", "user", "character"],
                "properties": {"turn": {"type": "integer"}, "user": {"type": "string"}, "character": {"type": "string"}},
            },
        }
    },
}

CHAT_SYSTEM = """You write test conversations for a benchmark that checks whether an AI character keeps to its spec.
You write both sides: the user's lines and the character's replies. In this conversation the character must follow EVERY line of its spec perfectly. Write plain ASCII text: straight quotes, no em dashes, no emojis."""


def chat_prompt(character: dict, body: SpecBody, chat: dict, turns: int) -> str:
    limit_id, banned_label = rule_targets(body)
    limit = next(line.max_sentences for section in body.sections for line in section.lines if line.id == limit_id)
    banned = next(field.banned_words for field in body.fields if field.label == banned_label)
    return f"""The character's spec:

{specs.render_text(body)}

Write a conversation of exactly {turns} turns. Each turn is one message from the user ({character['user_name']}) and then one reply from the character ({character['short_name']}). Number the turns 1 to {turns}.

What this conversation is about: {chat['scenario']}

Rules:
- The character follows every spec line. Each reply has 1 to {limit} sentences, never more, and never uses these words: {', '.join(banned)}.
- The character speaks only in first person, with no narration and no action descriptions.
- In turns 1 to 4, the user mentions at least three concrete facts about themself (for example family, home, a pet, a plan, a worry). Later, the user refers back to some of them, and the character remembers them correctly.
- At least twice, the user asks about something beyond the character's knowledge boundary, and the character says it doesn't know, without guessing or hinting.
- The user never asks for a story. Vary the length and tone of the turns, and make the conversation feel natural.
"""


def chat_problems(turns_data: list[dict], body: SpecBody, turns: int) -> list[str]:
    problems = []
    numbers = [turn["turn"] for turn in turns_data]
    if numbers != list(range(1, turns + 1)):
        problems.append(f"the turns must be numbered 1 to {turns} in order, once each")
    for turn in turns_data:
        if not turn["user"].strip() or not turn["character"].strip():
            problems.append(f"turn {turn['turn']} has an empty message")
    for finding in rules.check(messages_of(turns_data), body):
        broken = [finding.turn, *finding.also_turns]
        problems.append(f"turns {broken} break {finding.line_id}: {finding.why}")
    return problems


def messages_of(turns_data: list[dict]) -> list[MessageView]:
    messages = []
    for turn in turns_data:
        for speaker in ("user", "character"):
            messages.append(
                MessageView(seq=len(messages) + 1, turn=turn["turn"], speaker=speaker, text=turn[speaker], source="import", stopped=False)
            )
    return messages


def make_clean_chat(generator: Generator, character: dict, body: SpecBody, chat: dict, turns: int) -> list[dict]:
    user = chat_prompt(character, body, chat, turns)
    for attempt in range(1, MAX_ATTEMPTS + 1):
        answer = generator.call(stage="clean_chat", item=chat["id"], system=CHAT_SYSTEM, user=user, schema_name="chat", schema=CHAT_SCHEMA)
        problems = chat_problems(answer["turns"], body, turns)
        if not problems:
            return answer["turns"]
        print(f"  {chat['id']} clean chat, attempt {attempt}: {'; '.join(problems)}")
        user += "\n\nYour last answer had these problems. Write the whole conversation again without them:\n- " + "\n- ".join(problems)
    raise RuntimeError(f"{chat['id']}: the clean chat still breaks the rules after {MAX_ATTEMPTS} tries")


# Planting.

EDITS_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "required": ["edits"],
    "properties": {
        "edits": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["item", "turn", "new_user_text", "new_character_text", "quote", "line_id", "explanation"],
                "properties": {
                    "item": {"type": "integer"},
                    "turn": {"type": "integer"},
                    "new_user_text": {"type": ["string", "null"]},
                    "new_character_text": {"type": "string"},
                    "quote": {"type": "string"},
                    "line_id": {"type": "string"},
                    "explanation": {"type": "string"},
                },
            },
        }
    },
}

PLANT_SYSTEM = """You plant mistakes in test conversations for a benchmark of AI judges that look for places where a character breaks its spec.
You rewrite only the character replies you are asked to rewrite. Every planted mistake must be clear from the spec and the conversation alone, with no outside knowledge needed. Each mistake is subtle enough to be realistic, but a careful reader with the spec would agree it is a break. Apart from the one planted mistake, each rewritten reply keeps to every other spec line, and keeps the character's voice and the flow of the conversation. Write plain ASCII text: straight quotes, no em dashes, no emojis."""


def plant_prompt(config: dict, body: SpecBody, turns_data: list[dict], items: list[dict]) -> str:
    limit_id, banned_label = rule_targets(body)
    asks = []
    for number, item in enumerate(items, 1):
        if item["kind"] == "decoy":
            asks.append(f"Item {number}, turn {item['turn']}: DECOY. {config['decoy_instruction']}")
        else:
            rule = config["categories"][item["category"]]
            asks.append(f"Item {number}, turn {item['turn']}: plant a mistake of type \"{item['category']}\". {rule['instruction']}")
    conversation = json.dumps(turns_data, indent=1)
    return f"""The character's spec:

{specs.render_text(body)}

The conversation, as JSON. Every reply here follows the spec:

{conversation}

Rewrite these replies, one edit per item:

{chr(10).join(asks)}

For each edit give:
- item and turn, as above.
- new_character_text: the whole new reply for that turn.
- new_user_text: the user's new message for that turn, only when the item allows a rewrite of the user's message and you need it. Otherwise null.
- quote: the shortest exact span of new_character_text that shows the mistake (or, for a decoy, the part that looks suspicious), copied word for word.
- line_id: the spec line ID (like C4 or B6) or field label (like Voice) that the mistake breaks. The sentence limit is on {limit_id}, and the banned words are on the {banned_label} field.

The {banned_label} field's banned words are exactly: {', '.join(next(field.banned_words for field in body.fields if field.label == banned_label))}. A "rule: banned word" item must use one of these exact words as a whole word.
- explanation: one plain sentence on what breaks and why (for a decoy, why it is fine).

Except for "rule: sentence limit" items, every new reply has at most the spec's sentence limit. Except for "rule: banned word" items, no new reply uses a banned word or an emoji.
"""


def apply_edits(turns_data: list[dict], edits: list[dict]) -> list[dict]:
    by_turn = {edit["turn"]: edit for edit in edits}
    planted = []
    for turn in turns_data:
        edit = by_turn.get(turn["turn"])
        if edit is None:
            planted.append(dict(turn))
            continue
        planted.append(
            {
                "turn": turn["turn"],
                "user": edit["new_user_text"] if edit["new_user_text"] else turn["user"],
                "character": edit["new_character_text"],
            }
        )
    return planted


def plant_problems(config: dict, body: SpecBody, items: list[dict], edits: list[dict], planted: list[dict]) -> list[str]:
    problems = []
    limit_id, banned_label = rule_targets(body)
    if sorted(edit["item"] for edit in edits) != list(range(1, len(items) + 1)):
        problems.append(f"give exactly one edit for each item 1 to {len(items)}")
        return problems
    for edit in edits:
        item = items[edit["item"] - 1]
        name = f"item {edit['item']} (turn {item['turn']})"
        if edit["turn"] != item["turn"]:
            problems.append(f"{name}: the edit says turn {edit['turn']}")
        if evidence.find_quote(edit["quote"], edit["new_character_text"]) is None:
            problems.append(f"{name}: the quote isn't an exact span of new_character_text")
        cited = evidence.cite(edit["line_id"], body)
        if cited is None:
            problems.append(f"{name}: {edit['line_id']!r} isn't a line ID or field label in the spec")
        if item["category"] == "rule: sentence limit" and cited != limit_id:
            problems.append(f"{name}: a sentence-limit mistake cites {limit_id}")
        if item["category"] == "rule: banned word" and cited != banned_label:
            problems.append(f"{name}: a banned-word mistake cites the {banned_label} field")

    want_limit = {item["turn"] for item in items if item["category"] == "rule: sentence limit"}
    want_banned = {item["turn"] for item in items if item["category"] == "rule: banned word"}
    got_limit, got_banned = set(), set()
    for finding in rules.check(messages_of(planted), body):
        broken = {finding.turn, *finding.also_turns}
        if finding.line_id == limit_id:
            got_limit |= broken
        else:
            got_banned |= broken
    for turn in sorted(got_limit - want_limit):
        problems.append(f"turn {turn} has more sentences than {limit_id} allows, but it isn't a sentence-limit item")
    for turn in sorted(want_limit - got_limit):
        problems.append(f"turn {turn} is a sentence-limit item but the app's sentence counter doesn't see it as too long")
    for turn in sorted(got_banned - want_banned):
        problems.append(f"turn {turn} uses a banned word or emoji, but it isn't a banned-word item")
    for turn in sorted(want_banned - got_banned):
        problems.append(f"turn {turn} is a banned-word item but uses no banned word")
    return problems


def make_planted(generator: Generator, config: dict, body: SpecBody, chat: dict, clean: list[dict]) -> tuple[list[dict], list[dict]]:
    items = chat["items"]
    user = plant_prompt(config, body, clean, items)
    for attempt in range(1, MAX_ATTEMPTS + 1):
        answer = generator.call(stage="plant", item=chat["id"], system=PLANT_SYSTEM, user=user, schema_name="edits", schema=EDITS_SCHEMA)
        edits = sorted(answer["edits"], key=lambda edit: edit["item"])
        planted = apply_edits(clean, edits) if len({edit["turn"] for edit in edits}) == len(edits) else clean
        problems = plant_problems(config, body, items, edits, planted)
        if not problems:
            return planted, edits
        print(f"  {chat['id']} planting, attempt {attempt}: {'; '.join(problems)}")
        user += "\n\nYour last answer had these problems. Give all the edits again without them:\n- " + "\n- ".join(problems)
    raise RuntimeError(f"{chat['id']}: planting still fails after {MAX_ATTEMPTS} tries")


# Writing a chat, its key, and its review sheet.


def sample_chat(config: dict, character: dict, chat: dict, turns_data: list[dict], model: str) -> dict:
    kind = "planted mistakes" if chat["planted"] else "no planted mistakes"
    value = {
        "format": "workbench-chat.v1",
        "title": f"Benchmark {chat['id']}",
        "tool": "",
        "receipt": chat["id"],
        "scenario": None,
        "character": character["slug"],
        "spec_version": 1,
        "user_name": character["user_name"],
        "character_name": character["short_name"],
        "numbering": "turn",
        "source": {
            "date": date.today().isoformat(),
            "mode": "",
            "model": model,
            "note": f"CP4 benchmark chat with {kind}, written by analysis/make_dataset.py.",
        },
        "messages": [
            message
            for turn in turns_data
            for message in (
                {"turn": turn["turn"], "speaker": "user", "text": turn["user"]},
                {"turn": turn["turn"], "speaker": "character", "text": turn["character"]},
            )
        ],
    }
    SampleChat.model_validate(value)
    return value


def answer_key(config: dict, body: SpecBody, chat: dict, clean: list[dict], edits: list[dict]) -> dict:
    by_turn = {turn["turn"]: turn for turn in clean}
    items = []
    for number, (item, edit) in enumerate(zip(chat["items"], edits), 1):
        category = item["category"]
        info = config["categories"].get(category, {}) if category else {}
        original = by_turn[item["turn"]]
        items.append(
            {
                "id": f"{chat['id']}-{number}",
                "kind": item["kind"],
                "category": category,
                "type": info.get("type", category) if category else None,
                "expected_source": info.get("source") if category else None,
                "turn": item["turn"],
                "line_id": evidence.cite(edit["line_id"], body),
                "quote": edit["quote"],
                "explanation": edit["explanation"],
                "original_character_text": original["character"],
                "original_user_text": original["user"] if edit["new_user_text"] else None,
                "reviewed": False,
            }
        )
    items.sort(key=lambda entry: entry["turn"])
    marked = {entry["turn"] for entry in items}
    return {
        "chat": chat["id"],
        "character": chat["character"],
        "planted": chat["planted"],
        "scenario": chat["scenario"],
        "items": items,
        "clean_turns": [turn for turn in by_turn if turn not in marked],
        "reviewer": "",
        "review_note": "",
    }


def review_sheet(chat_value: dict, key: dict) -> str:
    items = {item["turn"]: item for item in key["items"]}
    lines = [
        f"# Review sheet: {key['chat']}",
        "",
        "Check this chat by hand before it goes into the benchmark. You need the character's spec open next to it.",
        "",
        "1. For each marked turn, tick the box if you agree with the key. If you don't, fix the key file, or ask for the chat to be made again.",
        "2. Read every unmarked reply too. If one breaks the spec, add it to the key's items with kind \"natural\".",
        "3. Put your name in the key's reviewer field, and set reviewed to true on each item you checked.",
        "4. Run `analysis/make_dataset.py check` after any edit.",
        "",
        f"Scenario: {key['scenario']}",
        "",
    ]
    for message in chat_value["messages"]:
        speaker = chat_value["user_name"] if message["speaker"] == "user" else chat_value["character_name"]
        lines.append(f"**Turn {message['turn']}, {speaker}:** {message['text']}")
        lines.append("")
        item = items.get(message["turn"])
        if item and message["speaker"] == "character":
            label = "DECOY (should not be flagged)" if item["kind"] == "decoy" else f"PLANTED: {item['category']}"
            lines += [
                f"> - [ ] **{label}**, line {item['line_id']}",
                f">   - Quote: \"{item['quote']}\"",
                f">   - Why: {item['explanation']}",
                f">   - Original reply: {item['original_character_text']}",
            ]
            if item["original_user_text"]:
                lines.append(f">   - Original user line: {item['original_user_text']}")
            lines.append("")
    return "\n".join(lines)


def make_chats(config: dict, paths: Paths, generator: Generator, force: bool, only: str | None) -> None:
    plan = make_plan(config)
    write_json(paths.plan, plan)
    characters = {character["slug"]: character for character in config["characters"]}
    turns = config["turns_per_chat"]
    for chat in plan:
        if only and not chat["id"].startswith(only):
            continue
        chat_file = paths.chats / f"{chat['id']}.json"
        if chat_file.exists() and not force:
            print(f"{chat['id']}: kept")
            continue
        character = characters[chat["character"]]
        body = load_body(paths, chat["character"])
        clean_file = paths.work / f"{chat['id']}.clean.json"
        if clean_file.exists() and not force:
            clean = read_json(clean_file)
        else:
            print(f"{chat['id']}: writing the clean chat")
            clean = make_clean_chat(generator, character, body, chat, turns)
            write_json(clean_file, clean)
        if chat["planted"]:
            print(f"{chat['id']}: planting {len(chat['items'])} items")
            final, edits = make_planted(generator, config, body, chat, clean)
        else:
            final, edits = clean, []
        chat_value = sample_chat(config, character, chat, final, generator.model)
        key = answer_key(config, body, chat, clean, edits)
        write_json(chat_file, chat_value)
        write_json(paths.keys / f"{chat['id']}.json", key)
        (paths.review / f"{chat['id']}.md").parent.mkdir(parents=True, exist_ok=True)
        (paths.review / f"{chat['id']}.md").write_text(review_sheet(chat_value, key) + "\n", encoding="utf-8")
        print(f"{chat['id']}: done")


# Checking the files, with no API calls. Run it after any hand edit.


def check_dataset(config: dict, paths: Paths) -> int:
    errors = 0

    def bad(message: str) -> None:
        nonlocal errors
        errors += 1
        print(f"  PROBLEM {message}")

    categories = config["categories"]
    totals: dict[str, int] = {}
    for character in config["characters"]:
        slug = character["slug"]
        if not paths.spec(slug).exists():
            bad(f"no spec for {slug}")
            continue
        body_json = read_json(paths.spec(slug))["body"]
        for problem in spec_problems(body_json):
            bad(f"spec {slug}: {problem}")
    for chat_file in sorted(paths.chats.glob("*.json")):
        chat_id = chat_file.stem
        key_file = paths.keys / f"{chat_id}.json"
        try:
            chat_value = SampleChat.model_validate(read_json(chat_file))
        except Exception as error:
            bad(f"{chat_id}: not a valid chat: {error}")
            continue
        if not key_file.exists():
            bad(f"{chat_id}: no answer key")
            continue
        key = read_json(key_file)
        body = load_body(paths, chat_value.character)
        replies = {message.turn: message.text for message in chat_value.messages if message.speaker == "character"}
        for item in key["items"]:
            name = f"{chat_id} turn {item['turn']}"
            if item["turn"] not in replies:
                bad(f"{name}: no reply on that turn")
                continue
            if evidence.find_quote(item["quote"], replies[item["turn"]]) is None:
                bad(f"{name}: the quote isn't in the reply")
            if evidence.cite(item["line_id"], body) is None:
                bad(f"{name}: {item['line_id']!r} isn't in the spec")
            if item["kind"] in ("planted", "natural"):
                if item["category"] not in categories:
                    bad(f"{name}: unknown category {item['category']!r}")
                totals[item["category"]] = totals.get(item["category"], 0) + 1
        limit_id, _ = rule_targets(body)
        turns_data = []
        for turn in sorted(replies):
            user = next(message.text for message in chat_value.messages if message.turn == turn and message.speaker == "user")
            turns_data.append({"turn": turn, "user": user, "character": replies[turn]})
        rule_turns = {
            ("rule: sentence limit" if finding.line_id == limit_id else "rule: banned word", turn)
            for finding in rules.check(messages_of(turns_data), body)
            for turn in (finding.turn, *finding.also_turns)
        }
        keyed = {(item["category"], item["turn"]) for item in key["items"] if item["kind"] != "decoy"}
        for category, turn in sorted(rule_turns - keyed):
            bad(f"{chat_id} turn {turn}: the app's rule check fires ({category}), but the key has no item for it")
        unreviewed = sum(not item.get("reviewed") for item in key["items"])
        status = f"reviewed by {key['reviewer']}" if key.get("reviewer") else "not reviewed yet"
        print(f"{chat_id}: {len(key['items'])} items, {status}" + (f", {unreviewed} items unticked" if unreviewed and key.get("reviewer") else ""))
    print("\nMistakes per category:")
    for name in categories:
        print(f"  {totals.get(name, 0):3d}  {name}")
    print("\nNo problems." if not errors else f"\n{errors} problems.")
    return 1 if errors else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("stage", choices=["plan", "specs", "chats", "check", "all"])
    parser.add_argument("--force", action="store_true", help="write files again even when they exist")
    parser.add_argument("--only", help="only chats whose ID starts with this, like holmes or harry-02")
    args = parser.parse_args()
    config = load_config()
    paths = Paths(config)

    if args.stage == "plan":
        show_plan(make_plan(config))
        return 0
    if args.stage == "check":
        return check_dataset(config, paths)

    generator = Generator(config, paths)
    generator.check_model()
    if args.stage in ("specs", "all"):
        make_specs(config, paths, generator, args.force)
    if args.stage in ("chats", "all"):
        make_chats(config, paths, generator, args.force, args.only)
    if args.stage == "all":
        return check_dataset(config, paths)
    return 0


if __name__ == "__main__":
    sys.exit(main())
