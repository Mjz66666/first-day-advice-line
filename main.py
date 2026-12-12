"""Write the First Day Advice bounty entry."""

import os

SENTENCE = "Treat every 'obviously' as a missing document: ask where it is written, and your first day will save someone's third week."


def validate(sentence: str) -> None:
    length = len(sentence)
    if not 1 <= length <= 140:
        raise ValueError(f"Entry must be 1–140 characters, got {length}")


def write_entry(sentence: str) -> None:
    output_dir = os.path.abspath(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as output_file:
        output_file.write(sentence + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    validate(SENTENCE)
    write_entry(SENTENCE)
