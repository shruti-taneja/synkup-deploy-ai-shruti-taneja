
import json
import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src")
)

import extract

VALID_OUTPUT = """
{
    "company_name": "Avisoft",
    "job_role": "Software Engineer",
    "minimum_cgpa": "Not mentioned",
    "salary_package": null,
    "application_deadline": "Not mentioned",
    "eligibility_and_qualifications": "MCA",
    "job_location": "Mohali",
    "required_skills": "Not mentioned",
    "training_stipend": "INR 15,000",
    "salary_missing": true
}
"""


def setup_test(monkeypatch, tmp_path, responses):
    monkeypatch.chdir(tmp_path)

    calls = []
    response_iterator = iter(responses)

    monkeypatch.setattr(
        extract,
        "extract_text",
        lambda pdf_path: "Sample placement notice"
    )

    def fake_extract_fields(text, validation_error=None):
        calls.append(validation_error)
        return next(response_iterator)

    monkeypatch.setattr(
        extract,
        "extract_fields",
        fake_extract_fields
    )

    extract.process_pdf("sample_input.pdf")

    output_path = tmp_path / "outputs" / "sample_output.json"

    with output_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    return data, calls


def test_retries_after_invalid_json(monkeypatch, tmp_path):
    data, calls = setup_test(
        monkeypatch,
        tmp_path,
        ["invalid json", VALID_OUTPUT]
    )

    assert len(calls) == 2
    assert calls[1] is not None
    assert "shape_invalid" not in data
    assert data["company_name"] == "Avisoft"


def test_retries_after_missing_fields(monkeypatch, tmp_path):
    data, calls = setup_test(
        monkeypatch,
        tmp_path,
        ["{}", VALID_OUTPUT]
    )

    assert len(calls) == 2
    assert calls[1] is not None
    assert "shape_invalid" not in data
    assert data["salary_missing"] is True


def test_flags_shape_invalid_after_second_failure(monkeypatch, tmp_path):
    data, calls = setup_test(
        monkeypatch,
        tmp_path,
        ["{}", '{"company_name": "Avisoft"}']
    )

    assert len(calls) == 2
    assert calls[1] is not None
    assert data["shape_invalid"] is True
