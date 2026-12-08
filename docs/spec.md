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

Some details may be missing, unclear, or presented differently across notices. A single notice may also contain multiple job roles with different requirements.

The tool should distinguish candidate requirements from general company information. For example, a company's technology stack must not automatically be treated as skills required from applicants.

## What comes out

The tool extracts available information and returns it as structured JSON.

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

**Missing information rule:** If a detail is not present in the notice, the output must say `"Not mentioned"`. The tool must not invent information.

The output should keep the internship stipend separate from the post-internship salary package.

### Worked example 1 — Ordinary input

**Source:** uEngage placement notice

**Input facts:** The notice lists four roles: AI Product Intern, React Frontend Intern, Tech Operations Intern and Graphic Designer Intern. It mentions Chandigarh IT Park as the location and an internship duration of 6 months to 1 year.

**Expected output (draft):**

See [ordinary.json](../evals/golden/ordinary.json) for the worked input, actual extractor output and expected output.

**OPEN:**
- Confirm whether multiple job roles should be represented as an array or separate records.
- Confirm whether internship duration should be added to the nine-field output schema.
- Verify the role-specific required skills against the original notice before finalizing the expected output.

### Worked example 2 — Awkward input

**Source:** Avisoft placement notice

**Input facts:** The notice mentions MCA/MSc 2027 candidates, 60% or above in Class 12 and graduation, and no active backlogs. It mentions a stipend of ₹15,000 per month for the first six months and an average TEC of 4.5 LPA after the internship, depending on performance. The job role and application deadline are not specified.

**Expected output (draft):**

See [awkward.json](../evals/golden/awkward.json) for the worked input, actual extractor output and expected output.

**OPEN:**
- Confirm whether the average TEC and monthly stipend should remain separate fields.
- Confirm whether Mohali and Jammu are both valid job locations for this role; the notice currently confirms company office addresses.
- Ensure company technology information is not incorrectly extracted as candidate-required skills.
- Confirm the final output schema and missing-value convention.

### Golden examples

The two worked examples are saved separately:

- [Ordinary example — uEngage](../evals/golden/ordinary.json)
- [Awkward example — Avisoft](../evals/golden/awkward.json)

These examples use real placement notices and preserve uncertain decisions with OPEN markers.