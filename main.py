"""One Line: The Funniest Excuse for Being Late to Work."""

from pathlib import Path

TEXT = "My Roomba unionized overnight, barricaded the hallway with my shoes, and only stood down after I signed a treaty granting it weekends and dental."

assert 0 < len(TEXT) <= 160


def main() -> None:
    print(TEXT)
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(TEXT + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
