"""Sincerely Not Sorry: A Housecat's One-Line Apology.

The entry is a single sentence in which a housecat apologises, without a
 shred of genuine regret, for knocking a full cup of coffee onto a
 keyboard. The cat files an incident report instead of saying sorry: the
 blame lands on an unsecured mug, a keyboard parked on the patrol route,
 and the human who left both unattended.

This program assembles that one sentence from its fragments and writes
 it, exactly as assembled, to the harness output file. It uses only the
 Python standard library, performs no network access, and always produces
 the same bytes.
"""

from pathlib import Path

# Fragments of the apology, in reading order. Each fragment carries its
# own punctuation; joining them with single spaces yields the sentence.
SENTENCE_FRAGMENTS = (
    "Sorry about the coffee on your keyboard;",
    "my incident report blames",
    "an unsecured mug,",
    "a keyboard parked on my patrol route,",
    "and a human who left both unattended.",
)

OUTPUT_FILENAME = "entry.txt"


def build_sentence(fragments=SENTENCE_FRAGMENTS):
    """Join the apology fragments into the single entry sentence."""
    return " ".join(fragment for fragment in fragments)


def resolve_output_path():
    """Return the path of the entry file the harness grades.

    The grading sandbox mounts its output directory at /output, so that
    location wins whenever it exists. Anywhere else (for example a local
    run) the file lands in an output/ directory next to this script.
    """
    sandbox_output = Path("/output")
    if sandbox_output.is_dir():
        return sandbox_output / OUTPUT_FILENAME
    return Path(__file__).resolve().parent / "output" / OUTPUT_FILENAME


def main():
    """Write the cat's one-line apology to the harness output file."""
    sentence = build_sentence()
    target = resolve_output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(sentence, encoding="utf-8")


if __name__ == "__main__":
    main()
