"""Finds API keys for the analysis scripts without printing them.

Looks, in order, at analysis/.env, app/.env, and a text file named like gpt-api*.txt or gpt-api in the repo root or the
folder above it, then at the shell (OPENAI_API_KEY, GEMINI_API_KEY). Git ignores all of these. A key is never written anywhere.
"""

from __future__ import annotations

import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENV_FILE = Path(__file__).resolve().parent / ".env"

PATTERNS = {
    "openai": re.compile(r"sk-[A-Za-z0-9_\-]{20,}"),
    "gemini": re.compile(r"AIza[A-Za-z0-9_\-]{30,}"),
}
NAMES = {"openai": "OPENAI_API_KEY", "gemini": "GEMINI_API_KEY"}
# Setting names that hold each key in an env file. app/.env uses the app's own names.
FILE_NAMES = {"openai": ("OPENAI_API_KEY", "OPENAI_COMPATIBLE_API_KEY"), "gemini": ("GEMINI_API_KEY",)}


def _files() -> list[Path]:
    found = [path for path in (ENV_FILE, ROOT / "app" / ".env") if path.exists()]
    for folder in (ROOT, ROOT.parent):
        for path in sorted(folder.iterdir()):
            if path.is_file() and path.name.lower().replace("_", "-").startswith("gpt-api"):
                found.append(path)
    return found


def find(kind: str) -> str | None:
    """A key file in the repo wins over the shell, so the key the team chose is the one used."""
    for path in _files():
        text = path.read_text(encoding="utf-8", errors="ignore")
        for line in text.splitlines():
            name, _, value = line.partition("=")
            value = value.strip().strip("\"'")
            if name.strip() in FILE_NAMES[kind] and value:
                return value
        match = PATTERNS[kind].search(text)
        if match:
            return match.group(0)
    return os.environ.get(NAMES[kind], "").strip() or None


def require(kind: str) -> str:
    value = find(kind)
    if not value:
        raise SystemExit(f"No {kind} key found. Put {NAMES[kind]}=... in analysis/.env, or a gpt-api.txt file in the repo root.")
    return value
