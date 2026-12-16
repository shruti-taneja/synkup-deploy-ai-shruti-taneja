
import json
from pathlib import Path


def test_eligibility_contains_required_conditions_in_all_runs():

    project_root = Path(__file__).resolve().parents[1]

    for run_number in range(1, 6):

        file_path = (
            project_root
            / "outputs"
            / "stability"
            / f"avisoft_input_run_{run_number}.json"
        )

        with file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        eligibility = data["eligibility_and_qualifications"].lower()

        # Check required facts, not exact sentence wording
        assert "60%" in eligibility
        assert "mca" in eligibility
        assert "m.sc" in eligibility
        assert "2027" in eligibility
        assert "backlog" in eligibility
