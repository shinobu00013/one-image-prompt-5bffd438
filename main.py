"""Emit the two-line image prompt entry for this competition."""

import os

PROMPT_LINE = (
    "Any subject caught mid-task beside a rain-streaked window, "
    "grey daylight, worn wood, quiet clutter"
)
FORCED_DETAIL = "one damp glove forgotten on the sill"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    entry = PROMPT_LINE + "\n" + FORCED_DETAIL + "\n"
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
