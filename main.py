"""Game character's Yelp review of the player. Writes /output/entry.txt."""
from pathlib import Path

LINE = (
    "★☆☆☆☆ Eleven respawns into the same spike pit, every healing herb "
    "eaten raw 'to save potions', then he rage-quit mid-death-animation. "
    "Sir, I live here."
)
MAX_CHARS = 199


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            break
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
