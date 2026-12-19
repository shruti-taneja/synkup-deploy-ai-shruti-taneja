# Found Mistake 1: Responsibility Added as a Required Skill

**Input:** `data/dirty/01_field_removed.pdf`

**Field:** `required_skills`

**AI output:**
`Communication, consultative selling, business development, objection handling`

**Source evidence:**
- Page 1, Eligible Streams: communication, consultative selling, and business development.
- Page 3, Core Roles & Responsibilities: "Manage objections" appears as a job responsibility.

**Mistake:**
The AI added `objection handling` to `required_skills`, even though the PDF does not state it as a required skill.

**Why it looked right:**
Objection handling is relevant to a sales role, so the answer sounds believable. But the extractor must report what the notice says, not infer additional skills from responsibilities.

**Expected behaviour:**
`required_skills` should be exactly:
`Communication, consultative selling, business development`
