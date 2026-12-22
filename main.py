import os

LINE = (
    "I knocked the wreath into the punch bowl at 7:07; "
    "30 guests wore it in turns, and now I'm head of decor."
)


def main():
    # Grader contract: one UTF-8 line of 1-280 characters.
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
