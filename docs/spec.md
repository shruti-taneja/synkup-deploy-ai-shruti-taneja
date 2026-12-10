# Project Specification

## What goes in

The tool accepts placement and internship notices in PDF format.

The input documents may contain:

- Company name and job role
- Eligibility criteria and minimum CGPA
- Salary package and training stipend
- Application deadline
- Job location
- Required skills and qualifications
- Internship duration

Some details may be missing, unclear, or presented differently across notices.

Some notices may contain multiple job roles with different requirements. However, the initial demo will handle one job role per notice. Support for multiple roles is out of scope for now.

The tool should distinguish candidate requirements from general company information. For example, a company's technology stack must not automatically be treated as skills required from applicants.

## What comes out

The output must be a JSON object containing all nine fields listed below. For each field, return the value stated in the notice, or apply the missing information rule when the value is absent.

The current expected output contains these nine fields:

1. `company_name`
2. `job_role`
3. `minimum_cgpa`
4. `salary_package`
5. `application_deadline`
6. `eligibility_and_qualifications`
7. `job_location`
8. `required_skills`
9. `training_stipend`

**Missing information rule:**

- Input: A placement notice with no salary information.
- Expected output: `salary_package` must be `null` and the output must include `salary_missing`.
- False case: A notice with no salary produces an invented salary such as `5 LPA`, or the output does not include `salary_missing`.
- Other missing fields must say `"Not mentioned"`. The tool must not invent information.

**Multiple roles — OUT OF SCOPE for initial demo:**

- Input: The uEngage notice listing four job roles.
- Initial demo: Handle one job role per notice. Extracting all four roles from one notice is not required.
- Revisit if the owner confirms the required output format (array or separate records).

**Required skills rule:**

- Input: The Avisoft notice mentioning Java, .NET, Python, PHP and JavaScript as company technology, without identifying them as applicant requirements.
- Expected output: `required_skills` must be `"Not mentioned"`.
- False case: The output lists any of those company technologies as candidate-required skills.

## Worked example 1 — Ordinary input

**Source:** uEngage placement notice

**Input facts:** The notice lists four roles: AI Product Intern, React Frontend Intern, Tech Operations Intern and Graphic Designer Intern. It mentions Chandigarh IT Park as the location and an internship duration of 6 months to 1 year. For the initial demo, only one job role will be handled from this notice.

**Expected output (draft):**

See [ordinary.json](../evals/golden/ordinary.json) for the worked input, actual extractor output and expected output.

**OPEN:**

- Confirm whether multiple job roles should be represented as an array or separate records.
- Confirm whether internship duration should be added to the nine-field output schema.
- Verify the role-specific required skills against the original notice before finalizing the expected output.

## Worked example 2 — Awkward input

**Source:** Avisoft placement notice

**Input facts:** The notice mentions MCA/MSc 2027 candidates, 60% or above in Class 12 and graduation, and no active backlogs. It mentions a stipend of ₹15,000 per month for the first six months and an average TEC of 4.5 LPA after the internship, depending on performance. The job role and application deadline are not specified.

**Expected output (draft):**

See [awkward.json](../evals/golden/awkward.json) for the worked input, actual extractor output and expected output.

**OPEN:**

- Confirm whether the average TEC and monthly stipend should remain separate fields.
- Confirm whether Mohali and Jammu are both valid job locations for this role; the notice currently confirms company office addresses.
- Ensure company technology information is not incorrectly extracted as candidate-required skills.
- Confirm the final output schema and missing-value convention.

## Golden examples

The two worked examples are saved separately:

- [Ordinary example — uEngage](../evals/golden/ordinary.json)
- [Awkward example — Avisoft](../evals/golden/awkward.json)

These examples use real placement notices and preserve uncertain decisions with OPEN markers.

## Failure behaviour

The default response is **partial with a flag** when only one field cannot be extracted. The tool must never silently hide a failure.

| Trigger | Response | What the caller sees | Flag |
|---|---|---|---|
| The file is not a valid PDF input | reject | "Invalid file. Please upload a valid PDF." No extraction is performed. | `invalid_file` |
| A field does not parse | partial with a flag | Other extracted fields are returned. The failed field is `null` if it is salary, with a warning that the field could not be extracted. | `field_unparsed` |
| The model API is down | retry | Retry up to two times. If both attempts fail, show "Model service unavailable. Please try again later." | `model_unavailable` |
| The API returns 429 (too many requests) | retry | Retry up to two times with a wait between attempts. If unsuccessful, show "Too many requests. Please try again later." | `rate_limited` |
| The JSON response is invalid or cut off | retry | Retry once. If the response is still invalid, show "The model returned an invalid response. Please try again." | `invalid_json` |
| The input is longer than the model can read in one call | reject | "Document is too long to process in one request. Please provide a shorter document." | `input_too_long` |

## Model plan

- **Model:** Gemini 3.5 Flash-Lite (`gemini-3.5-flash-lite`), called through the Google GenAI Python SDK.
- **Token usage and cost:** One earlier measured run used 4,535 input tokens and 578 output tokens (5,113 total), with an estimated paid-tier cost of ₹0.52. The model used for that measurement needs to be confirmed, so this is a historical estimate, not a confirmed cost for Gemini 3.5 Flash-Lite. Actual usage will be checked using API usage metadata.
- **Cache and reuse:** The extraction instructions and output field definitions are reused across notices. API context caching is not currently implemented. Each notice is processed separately.
- **Rules and cheaper processing:** Python and PyMuPDF handle PDF opening, text extraction, file validation, length checks and JSON validation. Gemini handles understanding the notice and extracting its fields. Simple checks should not require another model call.
- **Cost cap:** Set a provisional maximum budget of ₹1 per PDF extraction run, including retries. Stop further model calls if the cap would be exceeded. Review this cap against actual token usage and billing before production use.

## Boundaries

### IN SCOPE

- Accept placement and internship notices in PDF format and extract the nine defined fields.
- Report the CGPA and eligibility criteria exactly as stated in the notice.
- Flag missing or unclear information without inventing details.

### OUT OF SCOPE

- **Deciding student eligibility:** The tool reports the CGPA and eligibility criteria. The placement coordinator makes the eligibility decision. Revisit if the owner approves a clearly defined eligibility decision process.
- **Sending emails to students:** The current tool only extracts information and does not contact students. Revisit if the owner requests an email feature.

### PROVISIONAL

- Whether internship duration should be added to the nine-field output schema remains OPEN, pending the owner's decision.
- Whether multiple-role support should be added after the initial demo remains undecided.

### Tempted by, not built

- Automatically ranking students by CGPA. This is not built because the tool reports placement information; it does not make student selection decisions.