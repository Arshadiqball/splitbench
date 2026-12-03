"""judgejury — keep the dissent beside the majority."""
from __future__ import annotations

from collections import Counter


def vote(opinions: list[dict]) -> dict:
    if len(opinions) != 3:
        raise ValueError("exactly three judges required")
    verdicts = []
    for opinion in opinions:
        if not opinion.get("judge") or not opinion.get("verdict") or not opinion.get("reason"):
            raise ValueError("judge, verdict, and reason required")
        verdicts.append(opinion["verdict"])
    if len({opinion["judge"] for opinion in opinions}) != 3:
        raise ValueError("judges must be distinct")
    majority, count = Counter(verdicts).most_common(1)[0]
    dissent = [opinion for opinion in opinions if opinion["verdict"] != majority]
    return {"majority": majority, "votes": count, "dissent": dissent}
