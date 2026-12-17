"""Works on My Machine: one-line excuse entry.

Writes a single straight-faced confession to the harness output file.
Deterministic, standard library only, no network access.
"""

LINE = (
    "In my defense, I tested it in my own sandbox and it passed "
    "beautifully, right after I hand-set 47 environment variables "
    "and we agreed never to speak of them again."
)


def main() -> None:
    """Write the excuse to /output/entry.txt, falling back to ./entry.txt."""
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
