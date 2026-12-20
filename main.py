import os

LINE = (
    "Out of office until Monday: I've traded my keyboard for a hammock, "
    "so this auto-reply is the hardest anyone here will work all week."
)

def validate(line: str) -> str:
    """Return the entry unchanged, or fail loudly if it breaks the brief."""
    assert line == line.strip(), "entry must not have surrounding whitespace"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert line.isprintable(), "entry must contain only printable characters"
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Read back so a truncated or mangled write fails here, not at judging.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == line + "\n", "written entry does not match validated line"
    print(line)


if __name__ == "__main__":
    main()
