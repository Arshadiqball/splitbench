"""A verdict is kept only when the three judges agree."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['judgejury']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import judgejury

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, third):
    opinions = [
        {"judge": "a", "verdict": "keep", "reason": "matches"},
        {"judge": "b", "verdict": "keep", "reason": "matches"},
        {"judge": "c", "verdict": third, "reason": "differs"},
    ]
    row = judgejury.vote(opinions)
    if row["dissent"]:
        return _refuse("split")
    return _keep(directory, row["majority"])
