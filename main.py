import os

LINE = (
    "Snooze five: the blanket is charging rent, the bathroom tiles "
    "are arctic, and your 9 a.m. meeting just learned your name."
)


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def main():
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
