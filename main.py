"""Your Phone at 3%: A One-Line Comedy Contest.

Writes one original funny sentence, spoken by a phone whose battery
just hit 3%, to entry.txt in the output directory.
"""

import os
from pathlib import Path

LINE = (
    "I have 3% left, so choose: your boarding pass, your ex's "
    "apology draft, or the flashlight you're using to find my charger."
)


def output_dir() -> Path:
    """Return the directory entry.txt should be written to."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(override) if override else Path("/output")


def write_entry(line: str, directory: Path) -> Path:
    """Write the line (with a trailing newline) to entry.txt."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    return target


def main() -> None:
    write_entry(LINE, output_dir())


if __name__ == "__main__":
    main()
