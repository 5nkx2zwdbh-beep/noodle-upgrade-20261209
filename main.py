#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes the upgrade to entry.txt in $MAKEFUN_OUTPUT_DIR
(default /output). Egg yolk plus Kewpie plus garlic, tempered
with hot noodle water, emulsifies into a glossy broth that
fakes twelve hours of tonkotsu in about twelve seconds.
Deterministic, standard library only, no network.
"""

import os

LINE = (
    "Whisk an egg yolk, Kewpie mayo, grated garlic and the seasoning "
    "packet in the bowl, then ladle in hot noodle water: instant "
    "glossy tonkotsu-style broth, no pork required."
)


def validate(line):
    # The brief allows at most 180 characters, one sentence.
    assert 1 <= len(line) <= 179, len(line)
    assert "\n" not in line and line == line.strip()
    return line


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
