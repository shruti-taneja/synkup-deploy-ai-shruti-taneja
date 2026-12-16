
import json
import sys
from pathlib import Path

import pymupdf

# Add the project root to Python's import path
PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src import extract as extract_module


def test_running_batch_twice_keeps_same_output_count(
    tmp_path, monkeypatch
):
    # Create temporary input folder
    input_dir = tmp_path / "inputs"
    input_dir.mkdir()

    # Create two small PDF files
    for name in ["notice1.pdf", "notice2.pdf"]:
        document = pymupdf.open()
        page = document.new_page()
        page.insert_text((72, 72), f"Placement notice: {name}")
        document.save(input_dir / name)
        document.close()

    output_dir = tmp_path / "outputs"

    # Count actual extraction calls
    processed_files = []

    # Fake extraction to avoid Gemini API calls
    def fake_process_pdf(pdf_path, run_number=1, output_path=None):

        processed_files.append(Path(pdf_path).name)

        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        result = {
            "company_name": Path(pdf_path).stem,
            "job_role": "Software Developer"
        }

        with output_path.open("w", encoding="utf-8") as file:
            json.dump(result, file)

        return result

    monkeypatch.setattr(
        extract_module,
        "process_pdf",
        fake_process_pdf
    )

    # First batch run
    first_count = extract_module.run_batch(
        input_directory=input_dir,
        output_directory=output_dir
    )

    # Second batch run
    second_count = extract_module.run_batch(
        input_directory=input_dir,
        output_directory=output_dir
    )

    # Both runs must have the same output count
    assert first_count == 2
    assert second_count == first_count

    # Extraction must happen only twice
    assert len(processed_files) == 2

    # Manifest must contain two unique records
    with (output_dir / "manifest.json").open(
        "r", encoding="utf-8"
    ) as file:
        manifest = json.load(file)

    assert len(manifest["processed"]) == 2
