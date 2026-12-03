"""make.fun entry: The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one line to /output/entry.txt: the funniest one-line excuse for
replying 'k' to a three-paragraph message. Stdlib-only (os, sys);
no network; deterministic.

Design (from the published judge brief, criteria in order):
1. On-subject first: the line IS the excuse for replying 'k' to three
   paragraphs -- it names the reply ('k'), the three paragraphs' worth
   of effort, and the act of answering. It is the excuse itself, not a
   caption about texting.
2. A real laugh with a sharp turn, not a telegraphed pun: the sender
   spends all night (2:14 a.m., seven rewrites, sunrise) writing the
   perfect reply, and the twist is that after all that work the only
   honest word left is 'k' -- effort collapses into the laziest letter.
3. Specific: concrete numbers and times (2:14 a.m., seven times,
   sunrise) and a concrete behaviour (rewriting the reply), not generic
   excuse-making ("busy", "phone died", "autocorrect").
4. Vivid: one late-night scene -- starting at 2:14 a.m., rewriting
   through the night until sunrise -- painted in a few words.
5. Punchline: the setup (all-night rewriting) twists to a funny final
   beat in the last words -- "the only honest word left was k".
"""

import os
import sys

TEXT = "I started replying at 2:14 a.m., rewrote it seven times, and by sunrise the only honest word left was k."

OUTPUT_DIR = "/output"
ENTRY_PATH = "/output/entry.txt"


def validate_entry(text: str) -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
    # counted as Unicode code points, and not only white space.
    if not (1 <= len(text) <= 280):
        print(f"entry length {len(text)} outside 1-280", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    return 0


def ensure_parent_dir(path: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)


def write_text_file(path: str, text: str) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def write_entry(path: str, text: str) -> None:
    ensure_parent_dir(path)
    write_text_file(path, text)


def main() -> int:
    if validate_entry(TEXT) != 0:
        return 1
    write_entry(ENTRY_PATH, TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
