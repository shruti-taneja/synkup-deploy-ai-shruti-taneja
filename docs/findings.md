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

1. The ₹4.5 LPA compensation is not guaranteed because it depends on internship performance.
2. Permanent employment is offered only to candidates who successfully qualify after the internship.
3. The candidate's final work location may be either Mohali or Jammu, but the proposal does not specify individual allocation.

### Questions

1. What is the application deadline?
2. How are candidates assigned to Mohali or Jammu?
3. When does the two-year employment bond begin?
4. What are the conditions for permanent employment after the internship?

## 5. Combined Field Table – Three Inputs

| Field                | PlanetSpark                               | uEngage               | Avisoft                                                      |
| -------------------- | ----------------------------------------- | --------------------- | ------------------------------------------------------------ |
| Company              | PlanetSpark                               | uEngage               | Avisoft                                                      |
| Role                 | Business Development Counsellor (BDC)     | Four internship roles | Not specified in the reviewed role information               |
| Academic eligibility | All degrees; batches 2024–2027            | Not mentioned         | MCA and M.Sc. Computer Science; 60% in 12th and Graduation   |
| Salary / Stipend     | ₹6.50–₹7.20 LPA; ₹21,428 training stipend | Not mentioned         | ₹15,000/month stipend; average TEC ₹4.5 LPA after internship |
| Application deadline | Not mentioned                             | Not mentioned         | Not mentioned                                                |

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

## 8. Day 4 – Open Questions for the Extractor

### 1. Missing Field Representation

**QUESTION:** When a placement notice does not mention a field such as stipend, application deadline or eligibility, should the extractor return `null`, "Not mentioned", or another standard value?

**Who settles it:** Project owner.

**Why it matters:** This decision affects the JSON output structure and consistent handling of missing information.

### 2. Compensation Structure

**QUESTION:** When compensation contains fixed pay, variable pay, training stipend or performance-based stipend, should these be extracted into separate fields or combined into one compensation field?

**Who settles it:** Project owner.

**Why it matters:** This affects the compensation fields in the extraction schema.

### 3. Role-Specific Eligibility

**ASSUMING:** If a placement notice contains multiple roles with different eligibility criteria, the extractor should record eligibility separately for each role instead of combining all criteria.

**Who settles it:** Project owner.

**Why it matters:** This prevents eligibility requirements for one role from being incorrectly applied to another role.

### Day 4 Status

- [x] Five placement inputs compared.
- [x] Patterns identified.
- [x] Exceptions documented with source file and line references.
- [x] Owner decision questions prepared.
- [ ] Owner answers received and recorded.
- [ ] Comparison table updated based on an owner's answer.