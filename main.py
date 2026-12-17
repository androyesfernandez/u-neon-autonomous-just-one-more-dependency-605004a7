"""Just One More Dependency.

Writes one 107-character entry line to /output/entry.txt as UTF-8,
with no trailing newline. The 40-second install wait, apparently,
was the thinking time all along.
"""

from pathlib import Path


ENTRY = (
    "I need one more dependency: the 40-second install is the only "
    "thinking time anyone actually believes I did."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Validate the entry length, then write it exactly once."""
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(
            f"entry must be 1-200 characters, got {len(ENTRY)}"
        )

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
