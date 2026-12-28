"""Write the umbrella's one-sentence excuse for breaking in the rain."""

import os
from pathlib import Path

ENTRY = (
    "I did not break, I resigned: you ignore me all year, leave me dripping "
    "in the hallway, then act shocked when the wind offers me a better job "
    "as a kite."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
