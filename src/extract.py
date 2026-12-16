
import re
import os
import json
import time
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

    # Return complete response for text and token usage
    return response


# Validate raw JSON using Pydantic
def validate_output(data):

    validated_data = PlacementDetails.model_validate_json(data)

    return validated_data


# Collect Gemini token usage
def add_token_usage(response, totals):

    usage = response.usage_metadata

    if usage is None:
        print("Token usage information not available.")
        return

    totals["input"] += usage.prompt_token_count or 0
    totals["output"] += usage.candidates_token_count or 0
    totals["cached"] += usage.cached_content_token_count or 0
    totals["thoughts"] += usage.thoughts_token_count or 0


# Process one placement PDF and measure each stage
def process_pdf(pdf_path, run_number):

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

    # Step 1: Extract text from PDF
    start = time.perf_counter()

    text = extract_text(pdf_path)

    timings["PDF text extraction"] += time.perf_counter() - start

    # Step 2: Get initial extraction from Gemini
    start = time.perf_counter()

    response = extract_fields(text)

    timings["Gemini API call"] += time.perf_counter() - start

    add_token_usage(response, token_totals)

    raw_output = response.text

    # Step 3: Validate the first output
    start = time.perf_counter()

    try:

        validated_data = validate_output(raw_output)

    except ValidationError as first_error:

        timings["Pydantic validation"] += time.perf_counter() - start

        print("Initial validation failed.")
        print("Retrying once with validation error...")

        # Step 4: Retry once with validation error
        start = time.perf_counter()

        retry_response = extract_fields(
            text,
            validation_error=str(first_error)
        )

        timings["Gemini API call"] += time.perf_counter() - start

        add_token_usage(retry_response, token_totals)

        raw_output = retry_response.text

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

            cgpa_start = time.perf_counter()
            output_data = correct_cgpa(output_data, text)
            timings["CGPA correction"] += time.perf_counter() - cgpa_start

            print("Retry validation successful.")

    else:

        timings["Pydantic validation"] += time.perf_counter() - start

        output_data = validated_data.model_dump()

        cgpa_start = time.perf_counter()
        output_data = correct_cgpa(output_data, text)
        timings["CGPA correction"] += time.perf_counter() - cgpa_start

        print("Initial validation successful.")

    # Step 6: Save output
    start = time.perf_counter()

    os.makedirs("outputs", exist_ok=True)

    output_path = "outputs/" + os.path.basename(pdf_path).replace(
        "_input.pdf", "_output.json"
    )

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(output_data, file, indent=4, ensure_ascii=False)

    timings["Output saving"] += time.perf_counter() - start

    total_time = time.perf_counter() - total_start

    # Step 7: Print timings
    print("\nTIME TAKEN:")

    for stage, seconds in timings.items():
        print(f"{stage}: {seconds:.3f} seconds")

    print(f"Total processing time: {total_time:.3f} seconds")

    # Step 8: Print token usage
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
        "Billable output tokens (output + thinking):",
        token_totals["output"] + token_totals["thoughts"]
    )

    print("\nOutput saved:", output_path)


# Run the same input twice
if __name__ == "__main__":

    pdf_path = "01-inputs/avisoft_input.pdf"

    process_pdf(pdf_path, 1)
    process_pdf(pdf_path, 2)
