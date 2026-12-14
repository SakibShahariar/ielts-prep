#!/usr/bin/env python3
"""Check relative Markdown links in this repository using only the Python standard library."""

from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"!?(?:\[[^\]]*\])\((<[^>]+>|[^)\s]+)(?:\s+[\"'][^)]*[\"'])?\)")
REFERENCE_RE = re.compile(r"^\s*\[[^\]]+\]:\s*(<[^>]+>|\S+)", re.MULTILINE)
FENCE_RE = re.compile(r"^\s{0,3}(`{3,}|~{3,}).*$", re.MULTILINE)


def strip_fenced_code(text: str) -> str:
    lines = text.splitlines()
    output = []
    fence_char = None
    fence_len = 0
    for line in lines:
        match = re.match(r"^\s{0,3}(`{3,}|~{3,})", line)
        if match:
            token = match.group(1)
            if fence_char is None:
                fence_char, fence_len = token[0], len(token)
            elif token[0] == fence_char and len(token) >= fence_len:
                fence_char, fence_len = None, 0
            output.append("")
        elif fence_char is None:
            output.append(line)
        else:
            output.append("")
    return "\n".join(output)


def local_target(source: Path, raw: str):
    target = raw[1:-1] if raw.startswith("<") and raw.endswith(">") else raw
    if not target or target.startswith("#"):
        return None
    parsed = urlsplit(target)
    if parsed.scheme or parsed.netloc or not parsed.path:
        return None
    path = Path(unquote(parsed.path))
    candidate = (ROOT / path) if path.is_absolute() else (source.parent / path)
    try:
        candidate = candidate.resolve()
        candidate.relative_to(ROOT)
    except (OSError, ValueError):
        return (target, "path escapes repository")
    if not candidate.exists():
        return (target, "target does not exist")
    return None


def main() -> int:
    errors = []
    documents = sorted(ROOT.rglob("*.md"))
    for source in documents:
        text = strip_fenced_code(source.read_text(encoding="utf-8"))
        targets = [match.group(1) for match in LINK_RE.finditer(text)]
        targets.extend(match.group(1) for match in REFERENCE_RE.finditer(text))
        for raw in targets:
            problem = local_target(source, raw)
            if problem:
                errors.append((source.relative_to(ROOT), *problem))
    if errors:
        for source, target, reason in errors:
            print(f"{source}: {target} — {reason}")
        print(f"\nFound {len(errors)} broken local Markdown link(s) across {len(documents)} files.")
        return 1
    print(f"Checked local Markdown links in {len(documents)} files: all targets exist.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
