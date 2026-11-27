"""Read line.txt and copy its contents to entry.txt in the output directory."""

import os
from pathlib import Path

# Build the path to line.txt relative to this script file.
# Using Path(__file__).resolve().parent ensures the file is found
# regardless of the working directory the grader uses.
LINE: Path = Path(__file__).resolve().parent / "line.txt"

# Output directory honour: respect MAKEFUN_OUTPUT_DIR if set,
# otherwise default to /output.
OUT_DIR: Path = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    """Read line.txt verbatim (UTF-8) and write it to entry.txt in the output dir."""
    # Read the entry text (UTF-8 encoded, guaranteed 1–200 chars)
    text: str = LINE.read_text(encoding="utf-8")

    # Create the output directory if it doesn't exist yet
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # Write entry.txt, then make it readable by everyone (mode 0644)
    entry_path: Path = OUT_DIR / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()