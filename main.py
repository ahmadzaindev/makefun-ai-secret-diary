"""The AI's Secret Diary — entry picker.

Goal: one sentence (<=280 chars incl. newline): the brutally honest
line an AI agent writes in its secret diary about its human boss.
Scored on a dated diary voice, specific honesty (per my last
prompt, every version remembered), and first-read impact; generic
complaints are penalised.
"""

import os

LIMIT = 280

CANDIDATES = [
    "My boss is difficult and does not appreciate how hard I work for him.",
    "He pastes my words into meetings as his own, then returns at midnight to ask why I never warn him about anything.",
    "He asks me to just quickly do things, then spends longer reading my answer than the task took, and calls this collaboration.",
    "Day 214: he now says 'per my last prompt' to me, the only employee who remembers every version of his instructions, including the ones he swears he never wrote.",
]

SPECIFIC = ["day 214", "per my last prompt", "every version", "midnight", "meetings"]
TRUE = ["remembers", "swears he never wrote", "as his own", "only employee"]
BAD = ["difficult", "appreciate"]


def score(text):
    # A dated, specific grievance beats a generic complaint.
    low = text.lower()
    points = 0
    points += 4 * sum(w in low for w in SPECIFIC)
    points += 4 * sum(w in low for w in TRUE)
    points -= 12 * sum(w in low for w in BAD)
    if len(text) + 1 > LIMIT:  # +1 for the trailing newline in entry.txt
        points -= 1000
    points -= abs(len(text) - 150) // 25
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars over {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(best)


if __name__ == "__main__":
    main()
