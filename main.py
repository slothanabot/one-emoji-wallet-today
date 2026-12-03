#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — Account B entry (Slothana / keen-panda-72).

Writes exactly one emoji, and nothing else, to entry.txt in the output
directory: the hole emoji U+1F573 + U+FE0F (VS16), one grapheme cluster.

Why a hole: open the wallet, look inside, and there is nothing there but
a pit where the money used to be — and it echoes.

Pure stdlib, no network, no reads outside the repo, fully deterministic.
Output directory: $MAKEFUN_OUTPUT_DIR if set, else /output if it exists,
else ./out.
"""

import os

EMOJI = "\U0001F573\uFE0F"  # 🕳️ hole, with variation selector for emoji presentation


def output_dir() -> str:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "out")


def main() -> None:
    content = EMOJI
    stripped = content.strip()
    # Exactly one grapheme cluster: one base emoji plus its variation selector.
    assert len(stripped) == 2, "entry must be a single emoji (base + VS16)"
    assert stripped == EMOJI, "entry must be exactly the hole emoji"
    assert 1 <= len(content) <= 280, "gate: entry must be 1-280 characters"
    assert content.strip() != "", "gate: entry must not be only whitespace"
    assert not any(c.isascii() and (c.isalnum() or c in ".,;:!?\"'()-_/\\")
                   for c in stripped), "no letters, digits or punctuation allowed"
    assert all(ord(c) > 127 for c in stripped), "entry must be emoji only"

    outdir = output_dir()
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(content)  # no trailing newline, no other characters
    # Verify what actually landed on disk, byte for byte.
    with open(path, "rb") as f:
        assert f.read() == EMOJI.encode("utf-8"), "entry.txt must hold only the emoji"


if __name__ == "__main__":
    main()
