# SPDX-License-Identifier: MIT
"""Write a one-line Yelp-style review by a game character rating its player."""

import os
from pathlib import Path

ENTRY = (
    "★☆☆☆☆ Your rogue here: 97 lockpicks, 31 healing elixirs, none touched. "
    "You looted my sister's crypt 'for later,' then left the dragon key "
    "behind — pockets full of soup."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    assert written == ENTRY
    assert 1 <= len(written) <= 199
    assert "\n" not in written
    assert written.startswith("★")
    print(written)


if __name__ == "__main__":
    main()
