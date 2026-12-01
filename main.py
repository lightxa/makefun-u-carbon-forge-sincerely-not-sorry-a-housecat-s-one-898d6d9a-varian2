"""Sincerely Not Sorry: A Housecat's One-Line Apology (variant 2).

Writes one single sentence to /output/entry.txt: the apology a housecat
gives after knocking a full cup of coffee onto a keyboard, with no genuine
regret anywhere in it.

Voice: a deadpan incident report, not a sunbeam excuse. The cat files its
findings in bureaucratic order: an unsecured mug, a keyboard parked on its
patrol route, and a human who left both unattended. The blame lands on the
human in the last few words, which is where the joke sits.
"""

import os

ENTRY = (
    "Sorry about the coffee on your keyboard; my incident report blames "
    "an unsecured mug, a keyboard parked on my patrol route, and a human "
    "who left both unattended."
)


def check_entry(text: str) -> None:
    """Enforce the competition gate: 1-200 chars, valid UTF-8, one sentence."""
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry is {len(text)} characters, must be 1-200")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    text.encode("utf-8")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
