#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — one grandma text, at most 120 characters.

Candidates drafted (different angles):
 1. Tech accident:   "I accidentally liked your ex's photo from 2019. She knows. I told her you still cry. You're welcome."
 2. Will auction:    "Honey, I put you first in my will today. Your sister made a casserole. You have until Sunday."
 3. Dating app:      "Sweetie, I joined Tinder to find you a wife. Three men want ME instead. Your move."
 4. Soup guilt-trip: "I made your favorite soup. It's in the freezer next to my will. Both expire if you don't visit."
 5. Dead grandpa:    "Your grandfather says hi. He's been dead six years, so visit more or call a priest. Love you."
 6. Church gossip:   "I told the church ladies you're single and successful. One of those is a lie. Fix it by Christmas."
 7. Fall guilt:      "I fell today. I'm fine. The floor says hi and asks why you never visit either."
 8. Doctor defiance: "The doctor said no more bacon, so I told him he's no longer my doctor. Dinner Sunday, bring bacon."
 9. Cousin pressure: "Your cousin just got engaged. I told everyone you're next. Don't make Grandma a liar at bingo."
10. Emoji garden:    "Sweetie, I learned emojis for the garden club. They say the eggplant means something else?? Call me."
11. Password:        "Dear, the wifi password is your birthday. I changed it since you never call. Now the wifi won't either."
12. Hidden money:    "I hid $20 in your coat last winter. If you found it, you're welcome. If not, beat Goodwill to it."

Head-to-head duel (judge criteria: grandma text, joke lands, grandma voice,
one-read clarity, freshness):
- 10 loses: eggplant-emoji is a stock punchline, freshness fails.
- 11 loses: the wifi wordplay needs a second read to parse.
- 12 loses: warm, but no sharp turn; the laugh is a smile, not a laugh.
- 8 vs 7: both defiant/guilt; 7's talking floor is fresher, 8's bacon
  doctor is a known grandma trope. 7 advances.
- 5 vs 6: 5's dead-grandpa turn is bigger, but risks reading morbid over
  warm; 6 is safer and very grandma (church ladies + Christmas deadline).
  6 advances on voice, 5 on surprise — close.
- 4 vs 2: both will + food. 2 wins: the casserole auction and the Sunday
  deadline give it a sharper, more mischievous turn than 4's expiry gag.
- 3 vs 1: 3 is fresh and punchy, but "grandma on Tinder" is a familiar
  setup. 1 escalates in three beats (accident -> she knows -> I made it
  worse) and the specific "from 2019" makes it feel like a real text.
- Final, 1 vs 2 vs 6 vs 7: 6 and 7 are one-joke lines; 2 is excellent but
  will/casserole guilt is well-trodden grandma territory. 1 wins: it is
  unmistakably a text a grandma would send, the mischief is gentle but
  devastating, it lands in one read, and the ex-photo deep-like is a
  fresh, specific, modern-grandma disaster no stock line has.
"""

import os

# Revision (thinking_revised): the draft read like a narration, not a sent
# text. Adding "Sweetie," gives it grandma's voice and a clear recipient,
# and "cry over her" makes the humiliation specific instead of vague —
# same three-beat escalation, warmer and sharper, still under 120 chars.
TEXT = "Sweetie, I accidentally liked your ex's photo from 2019. She knows. I told her you still cry over her. You're welcome."


def main() -> None:
    # IO fix on rewrite: set a predictable umask before creating the output
    # so entry.txt is world-readable (0644) regardless of the runner's umask,
    # and chmod explicitly as a belt-and-braces guarantee. Joke unchanged.
    os.umask(0o022)
    assert 1 <= len(TEXT) <= 120, f"line must be 1-120 chars, got {len(TEXT)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
