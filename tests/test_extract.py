import json
from pathlib import Path


def test_output_contains_all_required_keys():

    output_path = Path("outputs/avisoft_output.json")

    with output_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    required_keys = {
        "company_name",
        "job_role",
        "minimum_cgpa",
        "salary_package",
        "application_deadline",
        "eligibility_and_qualifications",
        "job_location",
        "required_skills",
        "training_stipend",
        "salary_missing"
    }

    assert required_keys.issubset(data.keys())