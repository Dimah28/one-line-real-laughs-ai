import os
from pathlib import Path

# One line, real laughs: life with AI assistants.
ENTRY = "I asked my AI assistant to make me more productive; now it schedules my naps and judges my snacks."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
