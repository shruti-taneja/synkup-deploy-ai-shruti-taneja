
import os
import json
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

    return response.text


# Validate raw JSON using Pydantic
def validate_output(data):

    validated_data = PlacementDetails.model_validate_json(data)

    return validated_data


# Process one placement PDF
def process_pdf(pdf_path):

    # Step 1: Extract text from PDF
    text = extract_text(pdf_path)

    # Step 2: Get initial extraction from Gemini
    raw_output = extract_fields(text)

    # Step 3: Validate the first output
    try:

        validated_data = validate_output(raw_output)

        output_data = validated_data.model_dump()

        print("Initial validation successful.")

    except ValidationError as first_error:

        print("Initial validation failed.")
        print("Retrying once with validation error...")

        # Step 4: Retry once with the validation error
        raw_output = extract_fields(
            text,
            validation_error=str(first_error)
        )

        # Step 5: Validate the retry output
        try:

            validated_data = validate_output(raw_output)

            output_data = validated_data.model_dump()

            print("Retry validation successful.")

        except ValidationError as second_error:

            # Step 6: Flag output if retry also fails
            output_data = {
                "shape_invalid": True,
                "raw_output": raw_output,
                "validation_error": str(second_error)
            }

            print("Retry validation failed.")
            print("Output flagged as shape_invalid.")

    # Step 7: Save output
    os.makedirs("outputs", exist_ok=True)

    output_path = "outputs/" + os.path.basename(pdf_path).replace(
        "_input.pdf", "_output.json"
    )

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(output_data, file, indent=4, ensure_ascii=False)

    print("Output saved:", output_path)


if __name__ == "__main__":

    process_pdf("01-inputs/avisoft_input.pdf")
