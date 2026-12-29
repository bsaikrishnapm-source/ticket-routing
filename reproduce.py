"""Evaluate the original confidence-only policy on synthetic tickets."""
import json
import math
from pathlib import Path

CASES = Path(__file__).resolve().parent / "data" / "cases.json"


def probability(value):
    if (type(value) not in (int, float) or not 0 <= value <= 1
            or not math.isfinite(value)):
        raise ValueError("Expected a probability between 0 and 1")
    return value


def evaluate(rows, threshold):
    """Use only predictions to decide. Use labels afterwards for evaluation."""
    probability(threshold)
    if not rows or len({row["id"] for row in rows}) != len(rows):
        raise ValueError("Provide tickets with unique IDs")
    selected = []
    for row in rows:
        confidence = probability(row["confidence"])
        if type(row["urgent_flag"]) is not bool or type(row["urgent"]) is not bool:
            raise ValueError("Urgency labels must be boolean")
        if not row["urgent_flag"] and confidence >= threshold:
            selected.append(row)
    return {
        "automated": len(selected),
        "correct": sum(r["predicted_queue"] == r["expected_queue"] for r in selected),
        "missed": [r["id"] for r in selected if r["urgent"]],
    }


def routing():
    rows = json.loads(CASES.read_text(encoding="utf-8"))
    print("TICKET ROUTING — synthetic predictions")
    for threshold in (0.90, 0.95):
        result = evaluate(rows, threshold)
        print(f"threshold={threshold:.2f}: automated={result['automated']}/{len(rows)}, "
              f"correct={result['correct']}/{result['automated']}, "
              f"urgent_misses={len(result['missed'])}")
        expected = (9, 7) if threshold == .90 else (4, 4)
        assert (result["automated"], result["correct"]) == expected
        assert result["missed"] == ["T18"]


if __name__ == "__main__":
    routing()
