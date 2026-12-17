"""One Line: The Worst Advice You Ever Actually Followed.

Writes a single confessional line (1-140 characters) to /output/entry.txt.

The judge compares entries pairwise, weighing in order: on-topic (worst
advice actually followed), genuinely funny, specific advice plus damage,
originality, then punch and rhythm. Each candidate below was written for
this entry and scored on exactly those axes; crowded tropes (crypto,
tattoos, "follow your passion", texting an ex for its own sake) are
penalised on originality because a blind field of thousands will be full
of them. The winner must quote the advice, show the narrator obeying it,
and land the cost as a late twist in the final words.
"""

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Candidate:
    text: str
    advice: int      # how concretely the bad advice itself is named
    laugh: int       # first-read laugh or wince
    cost: int        # how concrete the damage is
    original: int    # fresh angle; crowded tropes score low
    punch: int       # rhythm and late twist, few wasted words


CANDIDATES = [
    Candidate(
        "'Never admit you don't know,' Dad said. I nodded through my "
        "Portuguese wedding vows and apparently married the officiant.",
        advice=9, laugh=10, cost=9, original=10, punch=9,
    ),
    Candidate(
        "My boss said, 'Reply-all shows leadership,' so I led 400 "
        "coworkers through my colonoscopy results.",
        advice=9, laugh=9, cost=9, original=8, punch=9,
    ),
    Candidate(
        "'Act like you belong,' my friend said; I gave a toast at the "
        "wrong wedding and now I'm godfather to a stranger's twins.",
        advice=8, laugh=9, cost=8, original=8, punch=8,
    ),
    Candidate(
        "My sister said 'Closure is healthy,' so I texted my ex for "
        "closure; we're remarried, and the problem has a mortgage now.",
        advice=8, laugh=8, cost=9, original=6, punch=8,
    ),
    Candidate(
        "'Just sign fast, seats go quick,' Dad said, so I co-own a "
        "haunted bounce house with a man named Dale.",
        advice=8, laugh=8, cost=8, original=9, punch=7,
    ),
    Candidate(
        "My therapist said 'Sit with your feelings'; I did, for six "
        "hours, in my ex's driveway, holding gas-station sushi.",
        advice=7, laugh=8, cost=7, original=8, punch=8,
    ),
    Candidate(
        "'Never look back,' my ex said; I didn't, reversed into her "
        "car, and now we share an insurance agent and a court date.",
        advice=8, laugh=7, cost=8, original=7, punch=7,
    ),
    Candidate(
        "Dad said 'Real men don't cry'; I held it in until a car "
        "commercial made me sob into a rotisserie chicken.",
        advice=8, laugh=8, cost=6, original=7, punch=8,
    ),
    Candidate(
        "'Be yourself,' my date coach said; myself brought a "
        "spreadsheet ranking her childhood traumas.",
        advice=7, laugh=8, cost=7, original=8, punch=8,
    ),
    Candidate(
        "'Follow your heart,' Mom said; it led me to my ex, a cult's "
        "open house, and a timeshare pitch with free shrimp.",
        advice=7, laugh=7, cost=7, original=5, punch=7,
    ),
    Candidate(
        "'Fake it till you make it,' my mentor said; I faked knowing "
        "Excel and now I run payroll for a company that pays in exposure.",
        advice=6, laugh=7, cost=7, original=4, punch=7,
    ),
    Candidate(
        "'Just put it on the card, future you will handle it'; future "
        "me is here, furious, and eating gas-station ramen.",
        advice=7, laugh=7, cost=7, original=4, punch=7,
    ),
    Candidate(
        "'Always negotiate,' Dad said; I haggled my own ransom down "
        "and the kidnappers kept me out of spite.",
        advice=8, laugh=9, cost=9, original=9, punch=8,
    ),
    Candidate(
        "'Measure once, trust yourself,' Dad said; I built a dog door "
        "the Great Dane now wears like a necklace.",
        advice=8, laugh=8, cost=7, original=9, punch=8,
    ),
    Candidate(
        "'Never read the manual,' Dad said; I assembled the crib into "
        "a bookshelf and the baby now sleeps in literature.",
        advice=8, laugh=8, cost=7, original=9, punch=8,
    ),
]


def score(cand):
    """Judge-order weighting: topic and laugh dominate, length never pays."""
    if not 1 <= len(cand.text) <= 140 or "\n" in cand.text:
        return -1
    return (
        cand.advice * 5
        + cand.laugh * 5
        + cand.cost * 4
        + cand.original * 3
        + cand.punch * 2
    )


def choose_candidate():
    return max(CANDIDATES, key=score)


def choose_line():
    return choose_candidate().text


def main():
    line = choose_line()
    assert 1 <= len(line) <= 140 and "\n" not in line and line.strip()
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
