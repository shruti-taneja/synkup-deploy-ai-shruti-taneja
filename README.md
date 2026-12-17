# AI Placement Notice Extractor

## 1. Project Overview

The AI Placement Notice Extractor is a Python-based tool that extracts important information from college placement and internship notices in PDF format.

It converts unstructured placement notices into structured JSON output.

## 2. Problem

Placement notices often contain information in different formats and sections. Students may find it difficult to quickly identify important details such as salary, eligibility, job location and application deadlines.

## 3. Solution

This project uses Gemini AI to extract important information from placement notices.

Python and Pydantic are used for processing and validating the extracted data. The results are saved in JSON format.

## 4. Information to Extract

The extractor identifies these fields:

- Company Name
- Job Role
- Minimum CGPA
- Salary Package
- Application Deadline
- Eligibility and Qualifications
- Job Location
- Required Skills
- Training Stipend
- Salary Missing Flag

## 5. Important Extraction Rules

- Never guess or invent missing information.
- Missing salary must be represented as `null`.
- If salary is missing, `salary_missing` must be `true`.
- If salary is available, `salary_missing` must be `false`.
- Other missing fields must contain `"Not mentioned"`.
- The current project supports one main job role per notice.

## 6. Technologies Used

- Python
- Gemini API
- Pydantic
- PyMuPDF
- Pytest
- Regular Expressions

## 7. Project Setup

### Requirements

- Python 3.13 or compatible version
- Git
- Gemini API key

### Step 1: Clone the repository

Open PowerShell or a terminal and run:

```bash
git clone https://github.com/shruti-taneja/synkup-deploy-ai-shruti-taneja.git
```

Open the project folder:

```bash
cd synkup-deploy-ai-shruti-taneja
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```bash
python -m pip install --upgrade pip
pip install google-genai pymupdf python-dotenv pydantic pytest
```

### Step 4: Configure the Gemini API key

Create a file named `.env` in the main project folder.

Add your Gemini API key:

```text
GEMINI_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your actual API key.

**Important:** Keep your API key private. Never upload your `.env` file to GitHub or share it publicly.

## 8. Add Placement Notices

Place your PDF placement notices inside:

```text
01-inputs/
```

Use anonymized documents and remove personal information before testing.

## 9. Run the Extractor

From the main project folder, run:

```bash
python src/extract.py
```

The extractor processes the PDF files in `01-inputs/`.

The extracted JSON files are saved in:

```text
outputs/batch/
```

A `manifest.json` file stores fingerprints of processed inputs to prevent duplicate processing.

Previously processed PDFs are skipped when the same input is run again.

## 10. Run Stability Testing

To run the five-run Avisoft extraction experiment:

```bash
python src/extract.py --stability
```

The results are saved separately in:

```text
outputs/stability/
```

## 11. Run Automated Tests

To run the test suite:

```bash
pytest -q
```

The tests check extraction validation, CGPA parsing, extraction stability and duplicate prevention.

GitHub Actions also runs the tests automatically when code is pushed to the repository.

## 12. Output

The extractor generates structured JSON files containing the extracted placement information.

Batch outputs:

```text
outputs/batch/
```

Stability outputs:

```text
outputs/stability/
```

## 13. Target Users

- College placement coordinators
- College students

## 14. Track

EXTRACT – synKup AI Engineer Internship

## 15. Project Status

Implemented features:

- PDF text extraction
- Gemini-based information extraction
- Pydantic validation
- CGPA decimal parsing
- Validation retry
- Batch processing
- SHA-256-based duplicate prevention
- Automated tests and GitHub Actions CI

The project is still being improved through testing and user feedback.

## 16. Developer

Shruti Taneja