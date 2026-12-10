"""The One-Sentence Dev Horror Story - final round entry.

Best-Version Evolution of the round-1 entry (score 537286, rank 906):
the Friday 5:47 PM deploy, the 6:02 clock, and the only person who
knew the rollback password, unreachable on a plane, are all kept.
The named weak point was a payoff that only stated a bad situation,
so a second, worse alert now lands the scare: the safety net itself
was hollow, every backup folder empty.
"""

import os

SETUP = "I deployed on Friday at 5:47 PM, and by 6:02 "
KEEPER = "the only person who knew the rollback password was on a plane "
ESCALATION = "with his phone off as a second alert lit my screen: "
PAYOFF = "every backup folder was empty."

BEATS = (SETUP, KEEPER, ESCALATION, PAYOFF)


def assemble(beats):
    """Join the named beats in story order: setup, keeper, escalation, payoff."""
    return "".join(beats)


ENTRY = assemble(BEATS)


def check(text):
    """Mirror the gate: UTF-8, 1-200 characters, one sentence."""
    if not text.strip():
        raise ValueError("entry is blank")
    if len(text) > 200:
        raise ValueError("entry exceeds 200 characters")
    marks = [ch for ch in text if ch in ".!?"]
    if marks != ["."] or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")
    return text


def main():
    text = check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        path = os.path.join(out_dir, "entry.txt")
    else:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    print(text)
    print(len(text), "characters")


if __name__ == "__main__":
    main()
