import os

TEXT = (
    "Family, fourth time at 2 AM: he stood barefoot in my cold glow, "
    "stared past the yogurt, took the cheese again, and even the "
    "leftovers are pretending to be asleep."
)


def main() -> None:
    assert TEXT == TEXT.strip() and "  " not in TEXT and "\n" not in TEXT
    assert TEXT.endswith(".") and TEXT.count(".") == 1  # exactly one sentence
    assert "fourth time" in TEXT and "2 AM" in TEXT
    assert 1 <= len(TEXT) <= 180, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
