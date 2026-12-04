#!/usr/bin/env python3
"""Generate a deterministic, one-sentence office joke entry."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

DEFAULT_OUTPUT_PATH = Path("/output/entry.txt")
MIN_ENTRY_LENGTH = 1
MAX_ENTRY_LENGTH = 199

JOKE = (
    "Nobody showed up to our 9 AM alignment sync, yet two AI note-takers "
    "still held the meeting and assigned me three action items."
)


def build_entry() -> str:
    """Validate and return the single-sentence office joke."""
    text = " ".join(JOKE.split())
    if not text:
        raise ValueError("Entry must not be empty.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line without line breaks.")

    char_count = len(text)
    byte_count = len(text.encode("utf-8"))
    if not (MIN_ENTRY_LENGTH <= char_count <= MAX_ENTRY_LENGTH):
        raise ValueError(
            f"Entry character count {char_count} must be between "
            f"{MIN_ENTRY_LENGTH} and {MAX_ENTRY_LENGTH}."
        )
    if not (MIN_ENTRY_LENGTH <= byte_count <= MAX_ENTRY_LENGTH):
        raise ValueError(
            f"Entry UTF-8 byte length {byte_count} must be between "
            f"{MIN_ENTRY_LENGTH} and {MAX_ENTRY_LENGTH}."
        )
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("Entry must be exactly one sentence ending with a period.")
    if "?" in text or "!" in text:
        raise ValueError("Entry must contain only one terminal punctuation mark.")
    return text


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Write the deterministic one-sentence office joke entry to disk."
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_PATH,
        help=f"Output file path (default: {DEFAULT_OUTPUT_PATH}).",
    )
    return parser.parse_args(argv)


def write_entry(output_path: Path, entry: str) -> None:
    """Create parent directories and write the UTF-8 entry file."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry, encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint."""
    args = parse_args(argv)
    try:
        entry = build_entry()
        write_entry(args.output, entry)
    except (OSError, ValueError) as exc:
        print(f"Error writing entry to '{args.output}': {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
