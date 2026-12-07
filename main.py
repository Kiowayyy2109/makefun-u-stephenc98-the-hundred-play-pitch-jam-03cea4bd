"""Echo Keeper - a make.fun entry for The Hundred-Play Pitch Jam.

The program writes one four-line game pitch to entry.txt: a name, a
one-sentence hook, the core loop of the first thirty seconds, and why
every run is different. The pitch is built to the published judge
brief: replayability first, then originality, clarity, buildability.
"""

import os

ENTRY = (
    "Name: Echo Keeper\n"
    "Hook: In blinding fog, ships flash you a secret rhythm - echo it "
    "back on your lighthouse lamp or they hit the rocks.\n"
    "Core loop: Watch a ship blink its call, memorize the beats, tap "
    "the same rhythm back before it drifts too close, and see it glide "
    "past the reef into harbour.\n"
    "Why replay: Every ship invents its own rhythm, fog thickens and "
    "wind shoves ships off line as the night goes on, and one wrong "
    "echo ends your streak - so each night is a new memory duel "
    "against your best."
)
MAX_CHARS = 800
MAX_WORDS = 120


def main() -> None:
    # The brief fixes the shape of the pitch: exactly four lines
    # (Name, Hook, Core loop, Why replay), at most 120 words and
    # 800 characters, plain text. Guard all three before writing.
    lines = ENTRY.split("\n")
    assert len(lines) == 4, f"pitch must be exactly 4 lines, got {len(lines)}"
    assert len(ENTRY.split()) <= MAX_WORDS, "pitch over the 120-word cap"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry length {len(ENTRY)} out of range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")

    # Read-back verification: the file on disk must be byte-identical
    # to ENTRY and still inside every gate.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert written.strip(), "entry.txt is only whitespace"
    print("verified entry.txt matches ENTRY")


if __name__ == "__main__":
    main()
