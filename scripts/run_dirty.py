import sys
import json
from pathlib import Path

# Project root ko Python path mein add karo
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.extract import extract_text, extract_fields, validate_output

files = [
    Path("data/dirty/01_field_removed.pdf"),
    Path("data/dirty/02_empty_field.pdf")
]

for pdf_path in files:
    print(f"\n========== {pdf_path.name} ==========")

    try:
        text = extract_text(str(pdf_path))
        data = extract_fields(text)

        print("AI Output:")
        print(json.dumps(data, indent=4, ensure_ascii=False))

        try:
            validate_output(data)
            print("Validation: PASSED")
        except Exception as error:
            print("Validation: FAILED")
            print(error)

    except Exception as error:
        print("Run Error:")
        print(type(error).__name__, error)