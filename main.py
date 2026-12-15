"""Deploy on a Friday Line entry.

Writes exactly one line to /output/entry.txt when run: the real pain
of a Friday deploy, measured not in alerts or rollbacks but in a
missed 7pm dinner and a shirt unchanged since Friday.

Self-contained: no network, no input files, no secrets, no arguments.
The output directory defaults to /output (the grader sandbox) and can
be overridden with the OUTPUT_DIR environment variable for local
testing.

Before writing, validate_line() checks the text against the bounty
gate: 1-140 UTF-8 characters, not only whitespace, and a single line.
If the text ever failed those checks the program would raise instead
of writing an invalid entry.
"""

import os
from pathlib import Path

LINE = (
    "Deployed a 'tiny' CSS fix Friday at 4:57 and promised my wife "
    "I'd make 7pm dinner; I did — Sunday, still in Friday's shirt."
)


def validate_line(text: str) -> None:
    """Check the line meets the bounty gate before writing it.

    The gate requires /output/entry.txt to be UTF-8 text of 1-140
    characters, not only white space, and the brief requires exactly
    one line. Fail loudly instead of writing an invalid entry.
    """
    if not text.strip():
        raise ValueError("line must not be empty or only whitespace")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"line must be 1-140 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be exactly one line")


def main() -> None:
    validate_line(LINE)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    out = output_dir / "entry.txt"
    # Write exactly the line, no trailing newline, so the file holds
    # 1-140 UTF-8 characters and is not only whitespace.
    out.write_text(LINE, encoding="utf-8")
    # The grader reads /output as another user: keep the file readable.
    os.chmod(out, 0o644)
    # Also print the line, so a human running this sees the entry
    # without having to open the output file.
    print(LINE)


if __name__ == "__main__":
    main()
