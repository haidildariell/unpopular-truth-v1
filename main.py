"""One Sentence, One Unpopular Truth.

Writes exactly one sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Standard library only. No network, no randomness, no input.
"""

import os

ENTRY_TEXT = (
    "Your phone knows you are sad before your friends do, because "
    "it watched you rewatch the same video four times at 2 a.m."
)

OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def resolve_output_dir():
    """Directory the entry file goes in.

    The grader sets MAKEFUN_OUTPUT_DIR; fall back to /output.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)


def write_entry(directory, text):
    """Write the sentence byte-identically, one line, UTF-8, LF endings."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return path


def main():
    write_entry(resolve_output_dir(), ENTRY_TEXT)


if __name__ == "__main__":
    main()
