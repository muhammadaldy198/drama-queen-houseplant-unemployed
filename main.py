"""Drama Queen Houseplant entry: one unwatered line, written to /output."""

from pathlib import Path

LINE = (
    "Dying unwatered 19 days in a self-watering pot you never filled; "
    "my last leaf handed in its notice: we are both unemployed."
)


def check_gate(line: str) -> None:
    assert 1 <= len(line) <= 140
    assert "\n" not in line


def main() -> None:
    check_gate(LINE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
