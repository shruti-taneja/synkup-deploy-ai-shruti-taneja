import json
from pathlib import Path


def test_all_evaluation_cases():
    cases_file = Path(__file__).with_name("cases.jsonl")

    with cases_file.open(encoding="utf-8") as file:
        cases = [json.loads(line) for line in file if line.strip()]

    assert len(cases) == 8

    for case in cases:
        assert "case_id" in case
        assert case["type"] in {"normal", "edge", "failure"}

        expected = case["expected"]
        actual = case["actual"]

        assert expected
        assert expected.keys() == actual.keys()

        for field, expected_value in expected.items():
            assert actual[field] is not None or expected_value is None
