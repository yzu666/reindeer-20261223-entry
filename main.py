"""Write the name of Santa's backup reindeer: On-Call Carl."""

import os

ENTRY = (
    "Meet On-Call Carl, Santa's backup reindeer: no glowing nose, "
    "just a headlamp, two energy drinks, and a pager he's ignored since 1998."
)


def main() -> None:
    """Write the one-line entry where the grader expects it."""
    try:
        os.makedirs("/output", exist_ok=True)
        output_path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        output_path = os.path.join("output", "entry.txt")

    with open(output_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY + "\n")

    print(ENTRY)


if __name__ == "__main__":
    main()
