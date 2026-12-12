"""Write the one-line honest restart popup to /output/entry.txt."""

import os

ENTRY = (
    "Restart required: we waited all morning, then picked your screen-share, "
    "40 tabs, and an unsaved invoice. Pick 'Later' and we'll return at a "
    "worse moment. [Now] [Later]"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
