"""Raccoon With A Mortgage: one fridge grumble at 2 AM, checked."""
import os
from pathlib import Path

BASE = Path(__file__).resolve().parent
MAX_CHARS = 160


def load_grumble() -> str:
    grumble = (BASE / "line.txt").read_text(encoding="utf-8").strip()
    assert grumble and "\n" not in grumble, "the fridge grumbles in one line"
    assert len(grumble) <= MAX_CHARS, f"grumble over {MAX_CHARS} chars"
    assert "shredded cheese" in grumble, "the cheese gets eaten by hand"
    assert "raccoon with a mortgage" in grumble, "the raccoon owns property"
    assert grumble.startswith("Oh, wonderful, 2 AM"), "the fridge opens sarcastic"
    return grumble


def run() -> None:
    grumble = load_grumble()
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(grumble + "\n", encoding="utf-8")
    print(grumble)


if __name__ == "__main__":
    run()
