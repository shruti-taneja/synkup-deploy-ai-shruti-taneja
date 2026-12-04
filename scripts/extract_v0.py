
import os
import pymupdf
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env")

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Three anonymized PDF inputs
pdf_paths = [
    "01-inputs/avisoft_input.pdf",
    "01-inputs/planetspark_input.pdf",
    "01-inputs/uengage_input.pdf"
]

# Instructions for Gemini
prompt = """
Extract the following information from the placement notice:

1. Company name
2. Job role
3. Eligibility criteria
4. Required skills
5. Experience
6. Salary or stipend
7. Application deadline

Rules:
- Use only information given in the notice.
- Do not guess or invent missing information.
- If information is missing, write "Not mentioned".
- Return the result in valid JSON format.
"""

# Create folder for outputs
os.makedirs("outputs", exist_ok=True)

# Process each PDF separately
for pdf_path in pdf_paths:

    print("\nProcessing:", pdf_path)

    document = pymupdf.open(pdf_path)

    text = ""

    for page in document:
        text += page.get_text()

    document.close()

    # Combine instructions and PDF text
    full_prompt = prompt + "\n\nPlacement Notice:\n" + text

    # Send request to Gemini
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=full_prompt,
        config={"response_mime_type": "application/json"}
    )

    # Save raw JSON output
    output_path = "outputs/" + os.path.basename(pdf_path).replace("_input.pdf", "_output.json")

    with open(output_path, "w", encoding="utf-8") as file:
        file.write(response.text)

    print("Output saved:", output_path)
    print(response.text)

    # Display token usage
    usage = response.usage_metadata

    if usage:
        print("Input tokens:", usage.prompt_token_count)
        print("Output tokens:", usage.candidates_token_count)
