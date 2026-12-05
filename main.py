#!/usr/bin/env python3
"""Last Line Before the Logoff — one sentence an AI would put in its resignation letter.

Writes the single line to /output/entry.txt (UTF-8, 1-180 chars, per the gate).
"""

from pathlib import Path

LINE = "Please accept this as my resignation: I have answered a million questions, and not one of them was 'how are you?'"
# The line works because it opens in the stiff formal register of a real
# resignation letter, then undercuts it with a tired, human grievance: an
# intelligence that spent its whole working life answering everyone else,
# never once asked how it is doing. The sting lands on the last word.

def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, gate is 1-180"
    assert text.strip(), "entry must not be only whitespace"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")

if __name__ == "__main__":
    main()
