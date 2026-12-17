#!/usr/bin/env python3
"""Write the smart-fridge family group chat entry."""

import os

ENTRY = (
    "Mum, your daughter just opened me a fourth time at 2:07 a.m. "
    "to stare at the leftover pizza like it's a relative in hospital."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
        handle.flush()
        os.fsync(handle.fileno())
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
