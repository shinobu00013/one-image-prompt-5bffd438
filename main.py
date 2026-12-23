"""Write the two-line entry: a reusable image prompt plus its forced detail."""

import os

PROMPT = (
    "Any subject caught mid-task by a rain-streaked window, "
    "grey daylight, worn wood, a muddy bootprint"
)
DETAIL = "a muddy bootprint on the floor"


def main() -> None:
    text = PROMPT + "\n" + DETAIL
    assert len(text) <= 140, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
