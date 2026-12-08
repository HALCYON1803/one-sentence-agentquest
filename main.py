#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea (one sentence, 1-240 characters) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The idea: a minted badge decays unless its holder recruits a brand-new
checker each week, so every badge becomes a recruitment channel — new
invitees mint their first badge and check in, and holders check in daily
to slow the fade. This is deliberately not another earn-and-keep 7-day
streak badge (the field is saturated with those); the decay plus
recruit-to-restore loop is what ties the badge to both more mints and
more daily check-ins.
"""

import os

SENTENCE = (
    "Give every minted badge a 7-day glow that fades one notch each day "
    "without a check-in, and let only a first-time check-in from a friend "
    "you invite restore a faded notch, so keeping your badge means bringing "
    "a new checker in every week."
)


def main() -> None:
    # Gate guard: the sealed scorer only accepts 1-240 characters, so refuse
    # to write an entry that could never be judged instead of shipping it.
    assert 1 <= len(SENTENCE) <= 240, "entry must be 1-240 characters"
    assert SENTENCE.count(".") == 1, "entry must be exactly one sentence"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
