import os

ENTRY = (
    "I stopped between 6 and 7 because the man from 6B pressed all fourteen "
    "buttons, then complained I was slow, so I upgraded him to express nowhere."
)


def main():
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
