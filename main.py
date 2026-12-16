"""Write the 2 A.M. bank text one-liner (gate: 1-179 characters)."""

import os

LINE = (
    "2:07 AM alert: $214 for a sword-shaped umbrella. Balance: $36.12. "
    "I used to be your savings account; now I'm just your getaway driver."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 179 characters.
    if not 1 <= len(LINE) <= 179:
        raise ValueError(f"line is {len(LINE)} characters, gate is 1-179")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
