import os
import json
import pymupdf

from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env")

# Connect to Gemini
client = genai.Client(api_key=api_key)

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

def extract_text(pdf_path):
    document = pymupdf.open(pdf_path)

    text = ""

    for page in document:
        text += page.get_text()

    document.close()

    return text

def extract_fields(text):

    prompt = """
    Extract these fields from the placement notice:

    1. company_name
    2. job_role
    3. minimum_cgpa
    4. salary_package
    5. application_deadline
    6. eligibility_and_qualifications
    7. job_location
    8. required_skills
    9. training_stipend
    10. salary_missing

    Rules:
    - Use only information from the notice.
    - Never guess or invent information.
    - For missing fields, use "Not mentioned".
    - If salary is missing, use null for salary_package
      and true for salary_missing.
    - If salary is available, use false for salary_missing.
    - Return valid JSON only.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt + "\n\nPlacement Notice:\n" + text,
        config={"response_mime_type": "application/json"}
    )

    return json.loads(response.text)

def validate_output(data):
    validated_data = PlacementDetails.model_validate(data)

    return validated_data

def process_pdf(pdf_path):

    # Step 1: Extract text from PDF
    text = extract_text(pdf_path)

    # Step 2: Extract fields using Gemini
    data = extract_fields(text)

    # Step 3: Validate the output
    validated_data = validate_output(data)

    # Step 4: Save validated JSON
    os.makedirs("outputs", exist_ok=True)

    output_path = "outputs/" + os.path.basename(pdf_path).replace(
        "_input.pdf", "_output.json"
    )

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(validated_data.model_dump(), file, indent=4)

    print("Output saved:", output_path)

if __name__ == "__main__":
    process_pdf("01-inputs/avisoft_input.pdf")