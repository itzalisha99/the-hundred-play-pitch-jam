"""The Hundred-Play Pitch Jam: VERBSMITH.

Writes the four-line game pitch to /output/entry.txt.
Stdlib only, fully deterministic: the same pitch on every run.
"""

import os

PITCH = (
    "Name: VERBSMITH\n"
    "Hook: Every quest must be solved with the seven random verbs you drew - dig, bribe, serenade, freeze - and nothing else.\n"
    "Core loop: In the first 30 seconds you draw your verbs, read the quest (\"smuggle a snowman through the desert\"), and spend your first verb to make a move.\n"
    "Why replay: Each run deals a new hand from 60 verbs and a new quest from 200, and your mastery log tracks which verbs you have ever won with - one more run to tick off \"serenade\".\n"
)


def verify_written(path):
    """Read the entry back and check it against the bounty gate."""
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    assert 1 <= len(text) <= 800, "gate: entry must be 1-800 chars, got %d" % len(text)
    assert text.strip(), "gate: entry must not be only whitespace"
    lines = text.strip().splitlines()
    assert len(lines) == 4, "pitch must be exactly 4 lines, got %d" % len(lines)
    assert len(text.split()) <= 120, "pitch must stay within 120 words"
    print("verified: %d chars, %d words, %d lines" % (len(text), len(text.split()), len(lines)))
    return text


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH)
    os.chmod(path, 0o644)
    print("wrote %s (%d chars)" % (path, len(PITCH)))
    verify_written(path)


if __name__ == "__main__":
    main()
