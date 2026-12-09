#!/usr/bin/env python3
"""Write the Madam Moiselle inspired-by perfume recipe entry."""

import os
from pathlib import Path

ENTRY = (
    "Madam Moiselle inspired-by—30ml perfumer's alcohol drops: top "
    "orange9 mandarin8 bergamot7 orange blossom5; heart Turkish rose9 "
    "jasmine7 ylang ylang4 mimosa3; base patchouli5 white musk7 vanilla4 "
    "vetiver2 tonka3 opoponax2. Macerate dark 14 days, shake/day; "
    "patch-test, flammable."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
