"""Write the One Line, 2027 prediction."""

import os
from pathlib import Path


SENTENCE = (
    "In 2027, an AI-run startup will buy out its founder for $1 billion: "
    "the person who automated every job will lose the last one."
)


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
