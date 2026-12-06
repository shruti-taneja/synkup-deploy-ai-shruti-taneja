# Differences Across Five Placement Inputs

| Input file | Company | Role(s) | Location | Eligibility | Compensation, duration & missing/unusual details |
|---|---|---|---|---|---|
| `avisoft_input.pdf` | Avisoft | Role not clearly specified | Mohali / Jammu | 60%+ in Class 12 and graduation; no active backlogs; MCA/MSc 2027 | ₹15,000/month; 6-month internship; average TEC 4.5 LPA after internship based on performance. [MISSING] Application deadline and clear job role. [ODD] 2-year bond; technology and major-client sections are empty. |
| `planetspark_input.pdf` | PlanetSpark | Business Development Counsellor (BDC) | Gurgaon | Graduates/postgraduates from 2024–2027; strong English; own laptop; relocation required | Initial training payout ₹21,428; CTC varies by process (₹6.5–7.2 LPA). [MISSING] Application deadline. [ODD] ₹1 lakh+ initial revenue target; US process involves night shifts. |
| `relinns_input.pdf` | Relinns | Multiple roles | Location as specified in the notice; no remote work for candidates with under 2 years' experience | Role-dependent eligibility; final-year bachelor's/master's students | ₹20,000/month for 6-month training; ₹6 LPA CTC. [MISSING] Application deadline. [ODD] 12-month commitment and ₹40,000/month training-cost penalty for early leaving. |
| `solitaire_input.pdf` | Solitaire Infosys | Junior Software Developer, Business Analyst, System Engineer, Assistant Technical Support, Application Developer | Not clearly specified | Final-year students from various streams; 60% throughout; no backlogs | ₹3.6–4.2 LPA; mandatory 6-month internship; stipend performance-based after at least 2 months if satisfactory. [MISSING] Application deadline. [NOT SPECIFIED] Day/night shift details. |
| `uengage_input.pdf` | uEngage | AI Product Intern, React Frontend Intern, Tech Operations Intern, Graphic Designer Intern | Chandigarh | General qualities mentioned; no specific degree, percentage or backlog criteria | 6 months–1 year; stipend not mentioned; PPO possible based on performance. [MISSING] Application deadline and stipend details. |

## Patterns

- All five notices contain different job roles and eligibility requirements.
- Location information varies: some notices specify a city, while others do not clearly specify it.
- Compensation structures differ, including fixed stipends, performance-based payouts and CTC.
- Internship duration varies.
- Application deadlines are missing from all five extracted inputs.

## Exceptions

- Avisoft: Empty technology and major-client headings — `docs/avisoft_text.txt`, lines 39–40.
- Avisoft: Average TEC compensation — `docs/avisoft_text.txt`, lines 63–64.
- Avisoft: Two-year bond — `docs/avisoft_text.txt`, line 72.
- Relinns: No employment bond versus 12-month commitment — `docs/relinns_text.txt`, lines 139–140 and 185.
- Relinns: Early exit cost — `docs/relinns_text.txt`, lines 242 and 246.
- Solitaire: Performance-based stipend — `docs/solitaire_text.txt`, lines 199–200.
- Solitaire: Shift details — `docs/solitaire_text.txt`, line 190.
- uEngage: Conditional PPO — `docs/uengage_text.txt`, lines 273–274 and 349.
- PlanetSpark: ₹1,00,000+ top-line generation checkpoint (License to Sell) — `docs/planetspark_text.txt`, lines 109–110.
- PlanetSpark: US Process requires night shifts — `docs/planetspark_text.txt`, line 124.

## Needs an Owner Decision

- Avisoft: What does average TEC of 4.5 LPA mean, and what are its conditions?
- PlanetSpark: Is the ₹1 lakh revenue target mandatory, and how is variable pay calculated?
- Relinns: How does the 12-month commitment relate to the no-bond statement and early exit cost?
- Solitaire: Is the stipend guaranteed, and what are the shift requirements?
- uEngage: Is the internship paid, what are the eligibility requirements, and how is duration decided?

## Owner / Cohort Response Status

No owner response has been received, and no cohort member was contacted as a stand-in. The owner-dependent table changes are therefore still pending.

## 9. Day 5 – Ranked Open Questions and Design Assumptions

### 1. Avisoft Compensation and Employment Bond

**QUESTION:** Is the average TEC of ₹4.5 LPA guaranteed after the internship, or does it depend on performance? What are the exact conditions of the two-year employment bond?

**Who settles it:** Panjab University placement coordinator or Avisoft HR.

**Why it matters:** The extractor must not treat average compensation as guaranteed or invent bond conditions.

### 2. Missing Field Representation

**ASSUMING:** If a placement notice does not mention a field, the extractor will return `null` instead of `"Not mentioned"` or removing the field.

**Who settles it:** Me (schema choice).

**Why it matters:** This keeps the JSON structure consistent.

### 3. Role-Specific Eligibility

**ASSUMING:** If a placement notice contains multiple roles with different eligibility criteria, the extractor will store eligibility separately for each role.

**Who settles it:** Me (schema choice).

**Why it matters:** This prevents eligibility requirements for one role from being incorrectly applied to another role.