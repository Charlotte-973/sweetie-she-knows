#!/usr/bin/env python3
"""One text message from Grandma, delivered as a single output file.

How the winning line was picked, in short:

The shortlist mixed several familiar Grandma moves: food as leverage,
church friends as a dating service, a will used as a scoreboard, and
technology handled with total confidence and no accuracy. Most of
those jokes announce their punchline early. A casserole threat, for
instance, is funny, but the reader can guess where it is heading
before the last clause arrives.

The ex-photo idea kept winning because it behaves like a real text
thread compressed into one bubble. First there is the accident, then
the cheerful admission that the other person has already seen it,
then the extra detail nobody asked her to share, and finally the
sign-off that treats the whole mess as a favour. Each beat makes the
previous one worse, which is exactly how a family group chat goes
sideways.

Specificity does the heavy lifting. Naming the year of the photo
turns a vague mishap into a deep scroll through somebody's old
posts, and that image is instantly recognisable. The affectionate
opening matters too: without it the message could read as spite,
whereas with it she sounds pleased with herself and faintly proud.

So the program below does almost nothing, on purpose. It checks the
line fits the length limit, writes it where the runner expects the
result, and makes sure the file can be read afterwards. All of the
work was in choosing the sentence; the code just hands it over.
"""

import os

# The sentence itself, kept exactly as chosen. It stays comfortably
# inside the limit while still carrying four separate comic beats.
TEXT = "Sweetie, I accidentally liked your ex's photo from 2019. She knows. I told her you still cry over her. You're welcome."


def deliver() -> None:
    """Write the chosen line to the runner's output directory."""
    # A predictable mask keeps the result readable no matter what
    # permissions the surrounding process started with.
    os.umask(0o022)
    # Guard the length here rather than trusting the constant above,
    # so a future edit to the joke cannot silently break the limit.
    assert 1 <= len(TEXT) <= 120, f"line must be 1-120 chars, got {len(TEXT)}"
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    target = os.path.join(destination, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    deliver()
