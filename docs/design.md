# AI Placement Notice Extractor — Design

**Spec:** `docs/spec.md` · **Track:** EXTRACT

## 1. The flow

Placement PDF → `extract_text()` (PyMuPDF) → `extract_fields()` (Gemini AI) → `validate_output()` (Pydantic) → Structured JSON.

## 2. Components

| Component | File | Input → Output | Possible failure |
|---|---|---|---|
| PDF Text Extractor | `src/extract.py` | PDF → Text | Invalid PDF |
| Gemini AI | `src/extract.py` | Text → Placement details | API error or incorrect extraction |
| Pydantic Validator | `src/extract.py` | Details → Validated data | Missing keys or invalid values |
| JSON Output | `outputs/` | Validated data → JSON file | File save error |

## 3. Model or rules

| Field / decision | Rule or model | Why / possible failure |
|---|---|---|
| Company Name | Gemini | Understands varied wording; unclear name |
| Job Role | Gemini | Identifies role; multiple roles |
| Minimum CGPA | Gemini | Finds requirement; missing value |
| Salary Package | Gemini + Python | Extracts salary; missing or unclear details |
| Application Deadline | Gemini | Finds deadline; ambiguous date |
| Eligibility and Qualifications | Gemini | Understands conditions; complex wording |
| Job Location | Gemini | Finds location; multiple locations |
| Required Skills | Gemini | Extracts required skills; may confuse company technologies with required skills |
| Training Stipend | Gemini | Identifies stipend; unclear details |
| Output validation | Pydantic | Checks keys and value types; invalid structure |

**Model:** Gemini 3.5 Flash-Lite (`gemini-3.5-flash-lite`). **Temperature:** `null` (not decided).  
**Prompt:** Currently defined inside scripts/extract_v0.py. 
**Output enforcement:** Pydantic schema/model.

## 4. Output validation

Pydantic validates Gemini's JSON before saving. Invalid output is rejected and an error is reported. Only validated data is saved.

## 5. Rejected alternative

**Alternative:** Using only Python rules without Gemini.  
**Reason:** Placement notices have varied formats, so fixed rules alone may not reliably extract all required fields.