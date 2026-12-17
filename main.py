#!/usr/bin/env python3
"""Write the umbrella's excuse to /output/entry.txt."""

import os

LINE = (
    "I didn't vanish \u2014 your coworker borrowed me for 'two minutes' in March, "
    "and since then my eight ribs have covered three school runs, a wedding "
    "queue and her leaking conservatory, so congratulations: I've been "
    "promoted from umbrella to roof."
)


def main() -> None:
    if not 1 <= len(LINE) <= 280 or "\n" in LINE:
        raise ValueError("entry must be one line of 1 to 280 characters")
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    final_path = os.path.join(output_dir, "entry.txt")
    temp_path = os.path.join(output_dir, ".entry.txt.tmp")
    with open(temp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.replace(temp_path, final_path)
    os.chmod(final_path, 0o644)


if __name__ == "__main__":
    main()
