# Day 2 Findings – AI Placement Notice Extractor

## 1. What I Was Given

I collected five real campus placement and internship notices with the help of my project owner.

The five input documents are:

1. PlanetSpark
2. uEngage
3. Avisoft
4. Relinns
5. Solitaire Infosys

**Input details:**

- Total original documents: 5
- Document format: PDF
- Original documents: `data/private/`
- Anonymized copies: `01-inputs/`

The original documents are kept privately in `data/private/`. Anonymized copies are stored in `01-inputs/`. Personal information such as names, phone numbers, email addresses and roll numbers has been removed or replaced where applicable.

## 2. PlanetSpark – Findings

### Observed

1. Company name: PlanetSpark.
2. Job role: Business Development Counsellor (BDC).
3. Job location: Gurgaon (Work from Office).
4. Experience: Fresher / Entry-Level.
5. Eligible batches: 2024, 2025, 2026 and upcoming 2027.
6. Eligible streams: All degrees.
7. Training period: 14 days.
8. Training stipend: ₹21,428.
9. Salary:
   - Domestic: ₹6.50 LPA.
   - Middle East: ₹6.50 LPA.
   - US: ₹7.20 LPA.
10. Application deadline: Not mentioned in the notice.
11. Selection process: PPT, Group Case Discussion, Competency and Sales Pitch Assessment, Final Leadership Interview.
12. Working days: 5 days per week.

### Assumed

1. The ₹21,428 training stipend may apply only during the initial 14-day onboarding period.
2. The candidate may be assigned to Domestic, Middle East or US processes by the company.
3. The final salary may depend on the process assigned to the candidate.
4. The variable component of the CTC may depend on performance.

### Questions

1. What is the application registration deadline?
2. Is the ₹21,428 training stipend guaranteed for every selected candidate?
3. How is the Domestic, Middle East or US process assigned?
4. Is the variable salary of ₹2.40 LPA performance-based?
5. Is relocation to Gurgaon mandatory for every selected candidate?

## 3. uEngage – Findings

### Observed

1. Company name: uEngage.
2. Internship roles:
   - AI Product Intern
   - React Frontend Intern
   - Tech Operations Intern
   - Graphic Designer Intern
3. Location: Chandigarh.
4. Internship duration: 6 months to 1 year.
5. PPO: Opportunity based on performance.
6. Selection process: Resume Screening, Online Assessment, Technical Interview, HR Discussion and Offer.
7. Stipend: Not mentioned in the notice.
8. Application deadline: Not mentioned in the notice.
9. Technologies for AI Product Intern include Python, OpenAI APIs, Claude APIs, Pandas and NumPy.
10. Technologies for React Frontend Intern include React, JavaScript, TypeScript, HTML and CSS.

### Assumed

1. The internship duration may vary depending on the role or candidate.
2. PPO selection may depend on the candidate's overall internship performance.
3. The stipend may differ by role, but the notice does not provide any details.

### Questions

1. What is the monthly stipend for each internship role?
2. Is the internship duration 6 months or 1 year for each role?
3. What are the eligibility criteria for each role?
4. What is the application deadline?
5. Is the PPO guaranteed after successful completion or based entirely on performance?
6. Are all four internship roles currently open?

## 4. Avisoft – Findings

### Observed

1. Company name: Avisoft.
2. Eligible courses: MCA and M.Sc. Computer Science.
3. Eligible batch: 2027.
4. Minimum percentage: 60% in 12th and Graduation.
5. Backlogs: No active backlogs in Graduation/Postgraduation.
6. Internship duration: 6 months.
7. Monthly stipend: ₹15,000.
8. Post-internship compensation: Average TEC of ₹4.5 LPA, depending on performance.
9. Selection process:
   - Company presentation and Q&A.
   - Written test (Technical Skills and Aptitude).
   - Technical interview.
10. Employment bond: 2 years.
11. Company offices: Mohali and Jammu.
12. Application deadline: Not mentioned in the proposal.

### Assumed

1. The notice mentions an average TEC of ₹4.5 LPA depending on performance, but whether this amount is guaranteed is unclear.
2. Permanent employment may depend on successful completion of the internship and the company's selection process.
3. The candidate's final work location may be either Mohali or Jammu, but the proposal does not specify individual allocation.

### Questions

1. What is the application deadline?
2. How are candidates assigned to Mohali or Jammu?
3. When does the two-year employment bond begin?
4. What are the conditions for permanent employment after the internship?

## 5. Combined Field Table – Three Inputs

| Field | PlanetSpark | uEngage | Avisoft |
|---|---|---|---|
| Company | PlanetSpark | uEngage | Avisoft |
| Role | Business Development Counsellor (BDC) | Four internship roles | Not specified in the reviewed role information |
| Academic eligibility | All degrees; batches 2024–2027 | Not mentioned | MCA and M.Sc. Computer Science; 60% in 12th and Graduation |
| Salary / Stipend | ₹6.50–₹7.20 LPA; ₹21,428 training stipend | Not mentioned | ₹15,000/month stipend; average TEC ₹4.5 LPA after internship |
| Application deadline | Not mentioned | Not mentioned | Not mentioned |

## 6. Initial Findings

1. Placement notices have different formats and structures.
2. Some notices contain one job role, while others list multiple internship roles.
3. Salary and stipend information may be missing or presented in different ways.
4. Eligibility criteria may be expressed through degrees, batches, percentages or experience.
5. Some compensation details depend on performance or other conditions.
6. Application deadlines are not always mentioned.
7. The extractor should not invent information that is absent from the source document.
8. Missing or unclear information should be flagged for verification.

## 7. Day 2 Status

- [x] Five original placement documents collected.
- [x] Five anonymized copies prepared.
- [x] Original documents stored in `data/private/`.
- [x] Anonymized copies stored in `01-inputs/`.
- [x] One input read from beginning to end.
- [x] Observations, assumptions and questions recorded.
- [x] Field table prepared using three inputs.
- [ ] Findings discussed with the project owner.

---

## 8. Day 5 – Open Questions and Design Assumptions

### 1. Avisoft Compensation and Employment Bond

**QUESTION:** Is the average TEC of ₹4.5 LPA mentioned in the Avisoft notice guaranteed after the internship, or does it depend on performance? What are the exact conditions of the two-year employment bond?

**Who settles it:** Panjab University placement coordinator or Avisoft HR.

**Why it matters:** The extractor must not treat average compensation as guaranteed or invent bond conditions.

### 2. Missing Field Representation

**INITIAL ASSUMPTION:** Missing fields would be represented using `null`.

**FINAL PROJECT RULE:**

- If salary is missing, `salary_package` must be `null` and `salary_missing` must be `true`.
- If salary is available, `salary_missing` must be `false`.
- Other missing fields must contain `"Not mentioned"`.

**Who settles it:** Me (final schema decision).

**Why it matters:** Consistent missing-field representation makes the JSON output predictable and easier to validate.

**Note:** This final rule supersedes the earlier assumption that every missing field should use `null`.

### 3. Role-Specific Eligibility

**INITIAL ASSUMPTION:** If a placement notice contains multiple job roles with different eligibility criteria, the extractor should store eligibility separately for each role.

**FINAL PROJECT SCOPE:** The current extractor handles one job role per notice. Multiple roles in a single notice are outside the current scope.

**Who settles it:** Me (scope decision).

**Why it matters:** This prevents eligibility requirements for one role from being incorrectly applied to another role.

### Day 5 – Follow-up

- [ ] Avisoft questions sent to the placement coordinator.
- [ ] If no reply is received, ask a cohort member to review the table design as a stand-in.
- [ ] Record the stand-in's name and feedback.
- [ ] Update the comparison table if an actual answer changes any detail.
- [ ] Commit `weekly/week-01.md`.
- [ ] Post Week 01 in the SynKUp cohort channel.

**Note:** Avisoft's average TEC and bond conditions are still unverified. Unknown details will not be invented.

---

## 9. Day 12 – Dirty-Data Runs

| Input file | What I got | Label |
|---|---|---|
| `01_field_removed.pdf` | `job_location` was extracted as "Not mentioned". | Handled |
| `02_empty_field.pdf` | `training_stipend` was extracted as "Not mentioned"; `salary_missing` remained `false`. | Handled |
| `03_unit_changed.pdf` | The changed salary format was recognised, but salaries for different processes were combined into one range and their labels were lost. | Partially handled |
| `04_broken_line.pdf` | The job role was correctly reconstructed despite the line break. | Handled |
| `05_second_role.pdf` | Business Development Counsellor (BDC) and Data Analyst were merged into one job role. | Incorrect extraction |
| `06_hinglish_line.pdf` | The output remained in English, but the effect of the Hinglish sentence could not be confirmed because the same information was already in the original notice. | Needs review |

### Overall Observations

1. Missing fields and empty fields were handled correctly in these tests.
2. The extractor reconstructed the job role despite a line break.
3. The changed salary format was recognised, but process-specific salary details were lost.
4. Two separate job roles were merged into one field.
5. The effect of the Hinglish sentence needs further testing.
6. The first two runs initially encountered temporary Gemini API 503 errors. Both succeeded on retry.

**Note:** No fixes were made during these dirty-data runs. The purpose was to observe and record the extractor's behaviour.

---

## 10. Day 13 – Prompt Baseline (Before Change)

Three placement notices were tested using the externalized prompt in `src/prompt.txt`.

### Baseline Results

| Input | Observed issue | Pydantic validation |
|---|---|---|
| Avisoft | Average TEC of 4.5 LPA was extracted as `salary_package`, although the notice did not confirm it as the offered salary package. | Passed |
| PlanetSpark | Laptop availability and willingness to relocate to Gurgaon were missing from `eligibility_and_qualifications`. | Passed |
| uEngage | Four different internship roles were combined into one `job_role` field, violating the one-role-per-notice scope. | Passed |

### Detailed Observations

**1. Avisoft**

- Extracted `salary_package`: `"4.5 LPA"`.
- The source describes this as average TEC depending on performance.
- It is not confirmed as a guaranteed offered salary package.
- Issue: Incorrect compensation field mapping.

**2. PlanetSpark**

- Extracted `salary_package`: `"Up to ₹7.2 LPA Total CTC"`.
- The source provides different salary figures for different processes.
- The output did not preserve the process-specific salary distinction.
- Laptop availability and relocation requirements were not included in the extracted eligibility information.
- Issue: Loss of compensation details and missing eligibility information.

**3. uEngage**

- Extracted four roles in one `job_role` field:
  - AI Product Intern
  - React Frontend Intern
  - Tech Operations Intern
  - Graphic Designer Intern
- The current project scope supports one job role per notice.
- Issue: Multiple roles merged into a single field.

### Overall Baseline Observation

All three outputs passed Pydantic structural validation.

However, structural validation does not guarantee factual accuracy. The outputs contained semantic extraction errors, including incorrect field mapping, missing information and multiple roles combined into one field.

**Purpose of the next test:** Change one prompt instruction and run the same three inputs again to compare the results before and after the prompt change.

---

## 11. Day 13 – Prompt Change and After-Change Results

### Prompt Change

The original prompt instruction:

> Never guess, assume, or invent information.

was replaced with:

> Never guess, assume, or invent information. Distinguish confirmed salary packages from average CTC, company revenue, or other compensation-related figures. Do not extract these figures as salary_package unless the notice explicitly identifies them as the offered package.

**Purpose:** Prevent average compensation figures from being incorrectly extracted as offered salary packages.

Only this instruction was changed. The same three input PDFs were used for comparison.

### 1. Avisoft – After Prompt Change

**Observed output:**

- `salary_package`: `null`
- `salary_missing`: `true`
- Training stipend: INR 15,000 for the first six-month internship period.
- Eligibility information: 60% or above in 12th and Graduation, no active backlogs, MCA and M.Sc. 2027 batch.
- Pydantic validation: Passed.

**Before vs After:**

| Field | Before | After |
|---|---|---|
| `salary_package` | `"4.5 LPA"` | `null` |
| `salary_missing` | `false` | `true` |

**Observation:** The updated prompt prevented the average TEC of ₹4.5 LPA from being extracted as the offered salary package.

**Result:** Improved field mapping.

### 2. PlanetSpark – After Prompt Change

**Observed output:**

- `salary_package`: Up to ₹7.2 LPA Total CTC.
- `salary_missing`: `false`.
- Job role: Business Development Counsellor (BDC).
- Job location: Gurgaon.
- Eligibility now includes English proficiency, personal laptop availability and willingness to relocate to Gurgaon.
- `required_skills`: `"Not mentioned"`.
- Pydantic validation: Passed.

**Before vs After:**

| Field | Before | After |
|---|---|---|
| `eligibility_and_qualifications` | Degree and batch details | Degree, batch, English proficiency, laptop and relocation requirements |
| `required_skills` | Communication, consultative selling, business development and English | `"Not mentioned"` |
| `salary_package` | Up to ₹7.2 LPA Total CTC | Up to ₹7.2 LPA Total CTC |

**Observation:**

1. Laptop and relocation requirements were captured after the prompt change.
2. However, `required_skills` regressed to `"Not mentioned"` despite the source containing relevant skills.
3. Process-specific salary distinctions were still not preserved.

**Result:** Partially improved, with a regression in required skills.

### 3. uEngage – After Prompt Change

**Observed output:**

- `job_role`: AI Product Intern, React Frontend Intern, Tech Operations Intern, Graphic Designer Intern.
- `eligibility_and_qualifications`: Students.
- `required_skills`: MS Excel, Communication, Problem Solving, Teamwork, Quick Learner, Attention To Detail, Adobe Suite, Photoshop, Canva, Basic Video Editing.
- `salary_package`: `null`.
- `salary_missing`: `true`.
- Pydantic validation: Passed.

**Before vs After:**

| Field | Before | After |
|---|---|---|
| `job_role` | Four roles merged | Four roles still merged |
| `eligibility_and_qualifications` | Detailed description | Only "Students" |
| `required_skills` | Skills extracted | Skills extracted |

**Observation:** The prompt change did not resolve the multiple-role extraction issue. Eligibility information also became less detailed.

**Result:** Role extraction issue persists; eligibility extraction regressed.

### Overall After-Change Observations

1. Avisoft's average TEC was no longer incorrectly extracted as the offered salary package.
2. PlanetSpark's laptop and relocation requirements were captured in eligibility information.
3. PlanetSpark's `required_skills` field regressed to `"Not mentioned"`.
4. PlanetSpark's process-specific salary details were still not preserved.
5. The uEngage after-change test was completed. Multiple roles were still merged, and eligibility information became less detailed.

**Important:** The Avisoft issue was incorrect field mapping, not an invented numerical value. The ₹4.5 LPA figure exists in the source notice as average TEC.



### Invented-Value Log – Before and After Prompt Change

| Input | Before prompt change | After prompt change |
|---|---|---|
| Avisoft | No confirmed invented value. Average TEC of 4.5 LPA was incorrectly mapped to salary_package. | No confirmed invented value. Salary was correctly represented as missing. |
| PlanetSpark | No confirmed invented value identified. Some eligibility information was omitted. | No confirmed invented value identified. Required skills were omitted. |
| uEngage | No confirmed invented value identified. Four roles were merged into one field. | No confirmed invented value identified. Four roles were still merged into one field. |

**Conclusion:** No confirmed fabricated values were identified in these three comparisons. The observed problems were incorrect field mapping, omission of information and multiple roles merged into one field. These observations are based on the recorded outputs and source notices.

### Validation Note

All completed after-change runs passed Pydantic validation.

Pydantic checks the output structure and data types. It does not independently verify whether the extracted information is factually correct.

---

## 12. Step 3 – Current Status

- [x] Moved the extraction prompt to `src/prompt.txt`.
- [x] Updated `extract_fields()` to read the external prompt file.
- [x] Configured Gemini to return JSON.
- [x] Ran three baseline inputs.
- [x] Recorded baseline extraction issues.
- [x] Changed one prompt instruction.
- [x] Re-ran Avisoft using the updated prompt.
- [x] Re-ran PlanetSpark using the updated prompt.
- [x] Re-run uEngage using the updated prompt.
- [x] Checked Pydantic validation for completed runs.
- [x] Implement validation-failure retry once with the error.
- [x] Add `shape_invalid` handling if the retry also fails.
- [x] Run three tests with broken output.
- [x] Complete the final before-and-after comparison.
- [x] Record invented-value observations before and after the prompt change.

**Current conclusion:** The prompt change improved Avisoft's salary classification and PlanetSpark's eligibility extraction, but it also caused a regression in PlanetSpark's required skills. More testing is needed before concluding that the prompt is consistently better.


---

## 13. Step 3 – Validation Retry Tests and Final Comparison

### Validation Retry Implementation

- Added Pydantic JSON validation using `model_validate_json()`.
- If the first validation fails, the validation error is sent to Gemini for one retry.
- If the retry also fails, the output is flagged with `shape_invalid: true`.

### Broken-Output Tests

Three automated tests were added in `tests/test_retry.py`.

| Test | Result |
|---|---|
| Invalid JSON followed by valid JSON | Passed |
| Missing required fields followed by valid JSON | Passed |
| Both initial and retry outputs invalid | Passed |

### Full Test Suite

Command: `pytest -q`

Result: 5 passed, 3 xfailed.

The three xfailed tests are existing expected failures.

### Before-and-After Error Classification

| Input | Before prompt change | After prompt change |
|---|---|---|
| Avisoft | Average TEC incorrectly mapped to salary_package | Correctly represented as missing salary |
| PlanetSpark | Laptop and relocation requirements missing | Captured, but required_skills regressed |
| uEngage | Four roles merged into one field | Multiple roles still merged; eligibility became less detailed |

### Invented-Value Observation

No confirmed fabricated value was identified in the recorded three-input comparison.

The Avisoft ₹4.5 LPA value was present in the source notice as average TEC. The error was incorrect field mapping, not numerical invention.

The recorded issues were primarily incorrect field mapping, missing information, and multiple roles merged into one field.

### Final Conclusion

The prompt change improved Avisoft salary classification and PlanetSpark eligibility extraction, but did not consistently improve all fields.

Pydantic validation and the one-retry mechanism are implemented and tested. Structural validation does not guarantee factual extraction accuracy.

## Day 14 – Timing and Cost Analysis

**Model:** Gemini 3.5 Flash-Lite (`gemini-3.5-flash-lite`)

### Execution Time

| Stage | Run 1 | Run 2 |
|---|---:|---:|
| PDF text extraction | 0.018 s | 0.018 s |
| Gemini API call | 1.878 s | 1.479 s |
| Pydantic validation | 0.000 s | 0.000 s |
| CGPA correction | 0.002 s | 0.001 s |
| Output saving | 0.004 s | 0.002 s |
| Total processing time | 1.903 s | 1.500 s |

### Token Usage

| Token type | Run 1 | Run 2 |
|---|---:|---:|
| Input tokens | 1073 | 1073 |
| Output tokens | 192 | 188 |
| Thinking tokens | 0 | 0 |
| Cached input tokens | 0 | 0 |

### Cost Calculation

**Google Gemini API paid-tier pricing:**
- Input: $0.30 per million tokens
- Output: $2.50 per million tokens
- Cached input: $0.03 per million tokens

**Price page:** https://ai.google.dev/gemini-api/docs/pricing

**Price page checked:** 16 December 2026

**USD to INR conversion:** $1 = ₹92.1139

| Measurement | Estimated cost |
|---|---:|
| Run 1 | ₹0.0739 |
| Run 2 | ₹0.0729 |
| Average cost per PDF | ₹0.0734 |
| Estimated cost for 1,000 similar inputs | ₹73.41 |

No cached tokens were used in either run.

These are estimated costs using paid-tier pricing. Actual charges depend on the API billing tier.

### Observations

1. Both runs completed successfully.
2. Gemini API calls took most of the processing time.
3. Pydantic validation and CGPA correction took very little time.
4. No cached tokens were reported.
5. This was a two-run test using one PDF, not a general performance benchmark.

## Day 15 – Five-Run Extraction Stability

### Test Setup

- **Input:** `01-inputs/avisoft_input.pdf`
- **Model:** Gemini 3.5 Flash-Lite (`gemini-3.5-flash-lite`)
- **Total successful runs:** 5
- **Output folder:** `outputs/stability/`
- **Purpose:** Check whether the extractor returns consistent results when the same PDF is processed multiple times.

### Five-Run Stability Results

| Field | Stable or Not | Note |
|---|---|---|
| company_name | Stable | All five runs returned Avisoft. |
| job_role | Stable | All five runs returned "Not mentioned". |
| minimum_cgpa | Stable | All five runs returned "Not mentioned". |
| salary_package | Stable | All five runs returned 4.5 LPA. However, this is average TEC, not a confirmed offered salary package. |
| application_deadline | Stable | All five runs returned "Not mentioned". |
| eligibility_and_qualifications | Not stable | The same main eligibility conditions were extracted, but their order and wording changed. |
| job_location | Stable | All five runs returned Mohali and Jammu. These are company office locations; candidate allocation is not confirmed. |
| required_skills | Stable | All five runs returned "Not mentioned". |
| training_stipend | Not stable | All runs returned INR 15,000, but Run 3 did not include the six-month duration. |
| salary_missing | Stable | All five runs returned false. This needs review because the salary classification is questionable. |

### Observations

1. Company name, job role, minimum CGPA and application deadline remained consistent across all five runs.
2. Eligibility information varied in wording and order, although the main conditions remained the same.
3. Training stipend amount remained consistent, but the duration was missing in Run 3.
4. The average TEC of 4.5 LPA was extracted as salary_package in all five runs.
5. The salary_missing field returned false in every run.
6. Consistent output does not always mean correct output. The average TEC still needs proper classification.
7. Gemini returned temporary 503 errors during testing. The five successful runs were eventually completed.

### Conclusion

The five-run experiment showed that most extracted fields were stable. Eligibility and training stipend details showed some variation in wording and completeness.

Exact string comparison is not suitable for every field. Property-based tests are more appropriate for fields where the same information can be expressed in different ways.

The salary classification also needs further review because the average TEC was consistently extracted as the offered salary package.

**Note:** The Day 13 after-prompt-change result for Avisoft showed a missing salary, whereas these five runs returned 4.5 LPA. This difference needs investigation before considering the salary extraction reliable.

## Day 15 – Batch Processing and Duplicate Prevention

### Batch Test Setup

- Input folder: `01-inputs/`
- Total PDF inputs: 5
- Track: EXTRACT
- Duplicate detection: SHA-256 fingerprint
- Manifest: `outputs/batch/manifest.json`

### Batch Run Results

| Measurement | First run | Second run |
|---|---:|---:|
| Total input PDFs | 5 | 5 |
| Newly processed | 5 | 0 |
| Previously processed and skipped | 0 | 5 |
| Failed inputs | 0 | 0 |
| Total unique completed outputs | 5 | 5 |

### Duplicate Prevention

1. Each PDF is identified using a SHA-256 fingerprint of its source file and extracted text.
2. The fingerprint is stored in `outputs/batch/manifest.json`.
3. Previously processed PDFs are skipped when the corresponding output file exists.
4. Failed inputs are not added to the processed manifest.
5. Each completed input has one output file, preventing duplicate extraction records.

### Automated Test

**Test file:** `tests/test_batch_idempotency.py`

The test creates two temporary PDF inputs and uses a fake extraction function to avoid Gemini API calls.

It runs the batch twice and checks:

- First run returns 2 completed outputs.
- Second run also returns 2 completed outputs.
- Extraction is called only twice.
- The manifest contains exactly 2 unique records.

**Command:** `pytest tests/test_batch_idempotency.py -v`

**Result:** 1 passed.

### Conclusion

The batch processed all five real placement PDFs successfully. On the second run, all five previously processed PDFs were skipped.

The automated test also confirmed that running the batch twice does not increase the number of completed outputs or create duplicate manifest records.