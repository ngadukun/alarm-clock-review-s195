#!/usr/bin/env python3
"""One-line alarm clock review, chosen by a tiny in-house comedy desk.

The desk drafts several candidate reviews, scores each for specificity
(a concrete time, a concrete button), escalation (the joke gets worse),
and a landing twist, then ships the winner under the 140-character cap.
Stdlib only, deterministic, no network.
"""

import os

CAP = 140

CANDIDATES = [
    # (line, specificity, escalation, twist)
    ("★★★★★ It screams at 6:30 like a fire alarm, rents me silence nine "
     "minutes at a time, and still expects a thank-you note.", 9, 8, 9),
    ("★☆☆☆☆ At 6:30 it shrieked, I slapped snooze, hit the radio instead, "
     "and now a weatherman is yelling that it is raining on my dreams.",
     9, 10, 9),
    ("★★★★★ Wakes me like a hostage negotiator: nine minutes of freedom, "
     "then it calls my bluff at full volume.", 7, 8, 8),
    ("★☆☆☆☆ My alarm has two settings, church bell and air raid, and "
     "somehow both go off before the coffee exists.", 8, 7, 7),
    ("★★★★☆ It knows my snooze finger better than I do, which is why the "
     "button is worn down to a shiny little confession.", 8, 6, 8),
    ("★☆☆☆☆ Threw it across the room at 6:31; it landed upright, still "
     "screaming, like it had trained for this.", 9, 8, 7),
]


def judge(candidate):
    line, specificity, escalation, twist = candidate
    if len(line) > CAP or "\n" in line:
        return -1
    # a review blurb should read like a review: stars up front, one breath
    bonus = 3 if line[0] in "★☆" else 0
    penalty = 1 if len(line) < 70 else 0     # too thin to land a scene
    return specificity * 3 + escalation * 4 + twist * 5 + bonus - penalty


def pick_winner():
    scored = sorted(CANDIDATES, key=lambda c: (-judge(c), c[0]))
    winner = scored[0][0]
    assert 1 <= len(winner) <= CAP
    assert "\n" not in winner
    return winner


def main():
    line = pick_winner()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
