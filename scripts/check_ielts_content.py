#!/usr/bin/env python3
"""Guard IELTS assessment guidance against known scoring contradictions."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MOCKS = ROOT / "writing" / "mocks"
NAMES = [f"Mock{i}_IELTS_Writing_for_ChatGPT.txt" for i in range(1, 6)]
BAD_MOCK = (
    r"act as a certified IELTS Writing examiner",
    r"max(?:imum)? Band 5",
    r"no clear overview.{0,50}(?:max|maximum|cap).{0,20}Band 5",
)
BAD_OVERVIEW = (r"no exact figures", r"no figures", r"figure-free", r"contains no specific figures")


def main() -> int:
    errors = []
    contents = {}
    for name in NAMES:
        path = MOCKS / name
        if not path.is_file():
            errors.append(f"Missing mock: {path.relative_to(ROOT)}")
            continue
        text = path.read_text(encoding="utf-8")
        contents[name] = text
        if "Act as an IELTS Writing coach providing an unofficial" not in text:
            errors.append(f"{name}: missing standard unofficial assessment instruction")
        for pattern in BAD_MOCK:
            if re.search(pattern, text, re.IGNORECASE):
                errors.append(f"{name}: prohibited wording: {pattern}")

    for number in (3, 4, 5):
        name = f"Mock{number}_IELTS_Writing_for_ChatGPT.txt"
        text = contents.get(name, "")
        for phrase in ("IMPORTANT ASSESSMENT LIMITATION", "not reliably scorable",
                       "Do not calculate definitive Task 1, Task 2 or combined Writing bands"):
            if phrase.casefold() not in text.casefold():
                errors.append(f"{name}: missing reconstruction safeguard: {phrase}")

    for relative in ("writing/IELTS-Exam-Day-Memorisation-Templates.md",
                     "writing/IELTS-Writing-Task1-Band8-9-Notes.md"):
        path = ROOT / relative
        text = path.read_text(encoding="utf-8")
        for pattern in BAD_OVERVIEW:
            if re.search(pattern, text, re.IGNORECASE):
                errors.append(f"{relative}: blanket overview figure ban: {pattern}")

    if errors:
        print("\n".join(f"ERROR: {error}" for error in errors))
        return 1
    print("IELTS content integrity: mock instructions, reconstruction safeguards and overview guidance are consistent.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
