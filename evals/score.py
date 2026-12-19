import json
from pathlib import Path

cases_file = Path(__file__).with_name("cases.jsonl")

with cases_file.open(encoding="utf-8") as file:
    cases = [json.loads(line) for line in file if line.strip()]

scores = {}

for case in cases:
    for field, expected in case["expected"].items():
        actual = case["actual"][field]
        if field not in scores:
            scores[field] = [0, 0]
        scores[field][1] += 1
        if actual == expected:
            scores[field][0] += 1

print(f"Total cases: {len(cases)}")
for field, (correct, total) in scores.items():
    percentage = correct / total * 100
    print(f"{field}: {correct}/{total} ({percentage:.1f}%)")