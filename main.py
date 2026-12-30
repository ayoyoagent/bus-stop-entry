import os

# The bus pleads its case with the three signals it never got: no cord
# pulled, no bell rung, nobody catching its mirror. One sentence in
# the bus's own sheepish voice, everyday detail doing the work.
# 89 characters, comfortably inside the 280-character gate — short
# enough that the punchline lands before the sentence runs out of road.
LINE = (
    "In my defense, nobody pulled the cord, rang the bell, "
    "or made eye contact with my mirror."
)
OUTPUT_PATH = "/output/entry.txt"


def main():
    """Write the bus's one-sentence excuse for the grader.

    The gate allows 1 to 280 characters and the brief demands exactly
    one sentence, so both are checked before writing: a later edit
    that breaks either fails loudly here instead of quietly producing
    an invalid entry. The trailing newline keeps the output a plain,
    well-formed text file, readable by whoever grades it.
    """
    assert 1 <= len(LINE) <= 280, (
        f"entry line is {len(LINE)} chars; it must fit the 280 gate"
    )
    assert LINE.count(".") == 1 and LINE.endswith("."), (
        "entry must be exactly one sentence"
    )
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
