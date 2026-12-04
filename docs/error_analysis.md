# Day 3 – AI Extraction Error Analysis

## Project: AI Placement Notice Extractor

**Track:** EXTRACT
**Model:** gemini-3.8-flash

I compared the AI-generated JSON outputs with the original placement notices to identify extraction errors.

### 1. Avisoft – Required Skills

**Error type:** Overconfidence

**Source text (Page 2):**

> We specialize in building enterprise, web, mobile, and desktop applications using all modern software technologies, including but not limited to Java, .NET, Python, PHP, and JavaScript.

**AI output\:can we chnage the file name&#x20;**



`required_skills: Java, .NET, Python, PHP, and JavaScript`

**Problem:**

The source describes technologies used by the company. It does not explicitly state that these are required skills for candidates. The AI interpreted company information as candidate requirements.

### 2. PlanetSpark – Eligibility Criteria

**Error type:** Omission

**Source text (Page 4):**

> Possession of a fully functional, personal professional laptop is a mandatory requirement.

> Ready to relocate to Gurgaon and adapt smoothly to the targeted target-driven business environment.

**AI output:**

The eligibility field mentions graduation batches and degree streams but does not include the laptop and relocation requirements.

**Problem:**

The AI missed important eligibility conditions mentioned in the job description.

### 3. PlanetSpark – Salary or Stipend

**Error type:** Omission

**Source text (Page 4):**

- Domestic Process – ₹6.50 LPA
- Middle East Process – ₹6.50 LPA
- US Process (Night Shift) – ₹7.20 LPA

**AI output:**

`Up to ₹7.2 LPA Total CTC (Training Stipend: ₹21,428 fixed payout for the initial phase)`

**Problem:**

The AI extracted the maximum package but omitted the salary breakdown for each process.

### 4. JSON Structure – Format Consistency

**Error type:** Format drift

**Observed output:**

- Avisoft – JSON array containing an object.
- PlanetSpark – Single JSON object.
- uEngage – JSON array containing an object.

**Problem:**

The outputs are valid JSON, but their top-level structures are inconsistent. This may create problems when another program reads the extracted data.

## Conclusion

The comparison identified three field-level extraction issues: one overconfidence error and two omission errors. I also identified one format consistency issue.

This shows that AI extraction needs source verification and a consistent output structure. The system should not assume missing information or change the meaning of the source text.
