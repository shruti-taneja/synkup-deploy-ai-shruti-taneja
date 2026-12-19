
import re
import os
import json
import time
import hashlib
import argparse
from pathlib import Path

import pymupdf
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel, ValidationError


# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env")


# Connect to Gemini
client = genai.Client(api_key=api_key)


# Extract CGPA without losing decimal values
def extract_minimum_cgpa(text):

    pattern = (
        r"\b(?:min(?:imum)?\s*)?CGPA\s*[:\-]?\s*(\d+(?:\.\d+)?)"
        r"|(\d+(?:\.\d+)?)\s*CGPA\b"
    )

    match = re.search(pattern, text, re.IGNORECASE)

    if match:
        value = match.group(1) or match.group(2)
        return float(value)

    return None


# Apply the correct CGPA value
def correct_cgpa(output_data, text):

    cgpa = extract_minimum_cgpa(text)

    if cgpa is not None:
        output_data["minimum_cgpa"] = str(cgpa)
    else:
        output_data["minimum_cgpa"] = "Not mentioned"

    return output_data


# Expected output structure
class PlacementDetails(BaseModel):
    company_name: str
    job_role: str
    minimum_cgpa: str
    salary_package: str | None
    application_deadline: str
    eligibility_and_qualifications: str
    job_location: str
    required_skills: str
    training_stipend: str
    salary_missing: bool


# Extract text from PDF
def extract_text(pdf_path):

    document = pymupdf.open(pdf_path)

    text = ""

    for page in document:
        text += page.get_text()

    document.close()

    return text


# Extract placement details using Gemini
def extract_fields(text, validation_error=None):

    prompt_path = os.path.join(
        os.path.dirname(__file__),
        "prompt.txt"
    )

    with open(prompt_path, "r", encoding="utf-8") as file:
        prompt = file.read()

    # Include validation error when retrying
    if validation_error:
        prompt += (
            "\n\nYour previous JSON output failed validation."
            "\nValidation error:\n"
            + validation_error
            + "\nReturn corrected JSON only."
        )

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt + "\n\nPlacement Notice:\n" + text,
        config={
            "response_mime_type": "application/json",
            "response_schema": PlacementDetails
        }
    )

    return response


# Validate raw JSON using Pydantic
def validate_output(data):

    return PlacementDetails.model_validate_json(data)


# Collect Gemini token usage
# Collect Gemini token usage safely
def add_token_usage(response, totals):

    usage = getattr(response, "usage_metadata", None)

    # Mock responses used in tests may not contain token metadata
    if usage is None:
        return

    totals["input"] += getattr(usage, "prompt_token_count", 0) or 0
    totals["output"] += getattr(usage, "candidates_token_count", 0) or 0
    totals["cached"] += getattr(usage, "cached_content_token_count", 0) or 0
    totals["thoughts"] += getattr(usage, "thoughts_token_count", 0) or 0

# Process one placement PDF
def process_pdf(pdf_path, run_number=1, output_path=None):

    print(f"\n========== RUN {run_number} ==========")

    total_start = time.perf_counter()

    timings = {
        "PDF text extraction": 0,
        "Gemini API call": 0,
        "Pydantic validation": 0,
        "CGPA correction": 0,
        "Output saving": 0
    }

    token_totals = {
        "input": 0,
        "output": 0,
        "cached": 0,
        "thoughts": 0
    }

    # Step 1: Extract PDF text
    start = time.perf_counter()
    text = extract_text(pdf_path)
    timings["PDF text extraction"] += time.perf_counter() - start

    # Step 2: Gemini extraction
    start = time.perf_counter()
    response = extract_fields(text)
    timings["Gemini API call"] += time.perf_counter() - start

    add_token_usage(response, token_totals)

    raw_output = (
        response.text
        if hasattr(response, "text")
        else response
    )

    # Step 3: Validate initial output
    start = time.perf_counter()

    try:

        validated_data = validate_output(raw_output)

    except ValidationError as first_error:

        timings["Pydantic validation"] += time.perf_counter() - start

        print("Initial validation failed.")
        print("Retrying once with validation error...")

        # Step 4: Retry once
        start = time.perf_counter()

        retry_response = extract_fields(
            text,
            validation_error=str(first_error)
        )

        timings["Gemini API call"] += time.perf_counter() - start

        add_token_usage(retry_response, token_totals)

        raw_output = (
            retry_response.text
            if hasattr(retry_response, "text")
            else retry_response
        )

        # Step 5: Validate retry output
        start = time.perf_counter()

        try:

            validated_data = validate_output(raw_output)

        except ValidationError as second_error:

            timings["Pydantic validation"] += time.perf_counter() - start

            output_data = {
                "shape_invalid": True,
                "raw_output": raw_output,
                "validation_error": str(second_error)
            }

            print("Retry validation failed.")
            print("Output flagged as shape_invalid.")

        else:

            timings["Pydantic validation"] += time.perf_counter() - start

            output_data = validated_data.model_dump()
            output_data["required_skills"] = keep_source_supported_skills(
                output_data["required_skills"],
                text
            )
            cgpa_start = time.perf_counter()
            output_data = correct_cgpa(output_data, text)
            timings["CGPA correction"] += time.perf_counter() - cgpa_start

            print("Retry validation successful.")

    else:

        timings["Pydantic validation"] += time.perf_counter() - start

        output_data = validated_data.model_dump()
        output_data["required_skills"] = keep_source_supported_skills(
            output_data["required_skills"],
            text
        )
        cgpa_start = time.perf_counter()
        output_data = correct_cgpa(output_data, text)
        timings["CGPA correction"] += time.perf_counter() - cgpa_start

        print("Initial validation successful.")

    # Step 6: Decide output location
    if output_path is None:

        os.makedirs("outputs", exist_ok=True)

        output_path = "outputs/" + os.path.basename(pdf_path).replace(
            "_input.pdf", "_output.json"
        )

    output_path = str(output_path)

    output_directory = os.path.dirname(output_path) or "."
    os.makedirs(output_directory, exist_ok=True)

    # Step 7: Save output
    start = time.perf_counter()

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(output_data, file, indent=4, ensure_ascii=False)

    timings["Output saving"] += time.perf_counter() - start

    total_time = time.perf_counter() - total_start

    # Step 8: Print timing
    print("\nTIME TAKEN:")

    for stage, seconds in timings.items():
        print(f"{stage}: {seconds:.3f} seconds")

    print(f"Total processing time: {total_time:.3f} seconds")

    # Step 9: Print token usage
    print("\nTOKEN USAGE:")
    print("Input tokens:", token_totals["input"])
    print("Output tokens:", token_totals["output"])
    print("Thinking tokens:", token_totals["thoughts"])
    print("Cached input tokens:", token_totals["cached"])

    print(
        "Uncached input tokens:",
        token_totals["input"] - token_totals["cached"]
    )

    print(
        "Billable output tokens:",
        token_totals["output"] + token_totals["thoughts"]
    )

    print("\nOutput saved:", output_path)

    return output_data


# Create a fingerprint using source PDF and extracted text
def calculate_pdf_fingerprint(pdf_path):

    source_bytes = Path(pdf_path).read_bytes()

    source_hash = hashlib.sha256(source_bytes).hexdigest()

    extracted_text = extract_text(pdf_path)

    content_hash = hashlib.sha256(
        extracted_text.encode("utf-8")
    ).hexdigest()

    combined_value = source_hash + ":" + content_hash

    fingerprint = hashlib.sha256(
        combined_value.encode("utf-8")
    ).hexdigest()

    return {
        "fingerprint": fingerprint,
        "source_hash": source_hash,
        "content_hash": content_hash
    }


# Load processed-input manifest
def load_manifest(manifest_path):

    if manifest_path.exists():

        with manifest_path.open("r", encoding="utf-8") as file:
            manifest = json.load(file)

        if "processed" not in manifest:
            manifest["processed"] = {}

        return manifest

    return {"processed": {}}


# Save manifest safely
def save_manifest(manifest_path, manifest):

    temporary_path = manifest_path.with_suffix(".tmp")

    with temporary_path.open("w", encoding="utf-8") as file:
        json.dump(manifest, file, indent=4, ensure_ascii=False)

    os.replace(temporary_path, manifest_path)


# Count completed unique extraction outputs
def count_completed_outputs(manifest):

    count = 0

    for record in manifest["processed"].values():

        output_path = Path(record["output_path"])

        if output_path.exists():
            count += 1

    return count


# Process all PDFs while skipping previously processed inputs
def run_batch(input_directory="01-inputs", output_directory="outputs/batch"):

    input_directory = Path(input_directory)
    output_directory = Path(output_directory)

    if not input_directory.exists():
        raise FileNotFoundError(
            f"Input folder not found: {input_directory}"
        )

    output_directory.mkdir(parents=True, exist_ok=True)

    manifest_path = output_directory / "manifest.json"

    manifest = load_manifest(manifest_path)

    pdf_files = sorted(
        path for path in input_directory.iterdir()
        if path.is_file() and path.suffix.lower() == ".pdf"
    )

    if not pdf_files:
        print("No PDF inputs found.")
        return count_completed_outputs(manifest)

    processed_this_run = 0
    skipped = 0
    failed = 0

    print("\n========== BATCH PROCESSING ==========")

    for index, pdf_path in enumerate(pdf_files, start=1):

        print(f"\nInput {index}: {pdf_path.name}")

        # Calculate source and content hashes
        hashes = calculate_pdf_fingerprint(pdf_path)

        fingerprint = hashes["fingerprint"]

        existing_record = manifest["processed"].get(fingerprint)

        # Skip if this exact input was already processed
        if existing_record:

            existing_output = Path(existing_record["output_path"])

            if existing_output.exists():

                print("Already processed. Skipping duplicate input.")
                skipped += 1
                continue

        # Use fingerprint in filename to preserve changed versions
        output_path = output_directory / (
            f"{pdf_path.stem}_{fingerprint[:12]}.json"
        )

        try:

            result = process_pdf(
                pdf_path,
                run_number=index,
                output_path=output_path
            )

            if not output_path.exists():
                raise RuntimeError("Extraction output file was not saved.")

            # Record only after output has been successfully saved
            manifest["processed"][fingerprint] = {
                "source_file": pdf_path.name,
                "source_sha256": hashes["source_hash"],
                "content_sha256": hashes["content_hash"],
                "fingerprint": fingerprint,
                "output_path": str(output_path),
                "status": (
                    "shape_invalid"
                    if result.get("shape_invalid")
                    else "completed"
                )
            }

            save_manifest(manifest_path, manifest)

            processed_this_run += 1

        except Exception as error:

            print(f"Processing failed: {error}")
            print("This input was not added to the processed manifest.")
            failed += 1

    total_records = count_completed_outputs(manifest)

    print("\n========== BATCH SUMMARY ==========")
    print("Newly processed inputs:", processed_this_run)
    print("Previously processed inputs skipped:", skipped)
    print("Failed inputs:", failed)
    print("Total unique completed outputs:", total_records)

    return total_records


# Run the five-run stability experiment when requested
def run_stability():

    pdf_path = "01-inputs/avisoft_input.pdf"

    os.makedirs("outputs/stability", exist_ok=True)

    file_name = Path(pdf_path).stem

    for run_number in range(1, 6):

        output_path = (
            f"outputs/stability/{file_name}_run_{run_number}.json"
        )

        if os.path.exists(output_path):

            print(f"Run {run_number} already completed. Skipping.")
            continue

        try:

            process_pdf(
                pdf_path,
                run_number=run_number,
                output_path=output_path
            )

        except Exception as error:

            print(f"Run {run_number} failed: {error}")
            print("Run the stability command again to resume.")
            break


# Main program
if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--stability",
        action="store_true",
        help="Run the five-run Avisoft stability experiment"
    )

    args = parser.parse_args()

    if args.stability:

        run_stability()

    else:

        run_batch()

def keep_source_supported_skills(skills, source_text):

    source_lower = source_text.lower()

    supported_skills = [
        skill.strip()
        for skill in skills.split(",")
        if skill.strip().lower() in source_lower
    ]

    return ", ".join(supported_skills)