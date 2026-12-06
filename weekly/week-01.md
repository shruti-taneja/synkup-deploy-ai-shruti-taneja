# Week 01: AI Placement Notice Extractor

**Done:** Set up the project using Python and Gemini API. Created `scripts/extract_v0.py` to extract placement details from PDFs and tested it on three notices: Avisoft, PlanetSpark and uEngage. Saved the results as JSON files, compared five placement notices and documented their differences in `docs/DIFFERENCES.md`. Added open questions and design assumptions in `docs/findings.md`.

**Broke:** Gemini returned inconsistent JSON structures and missed important details from the PlanetSpark notice, including English proficiency, the own-laptop requirement and relocation to Gurgaon. For Avisoft, it incorrectly identified company technology details as candidate skills. I found these issues by comparing the output with the original PDFs.

**Blocked:** Awaiting clarification from the Panjab University placement coordinator or Avisoft HR about whether the average TEC of ₹4.5 LPA is guaranteed and what the conditions of the two-year employment bond are.

**Help I gave:** No documented peer assistance this week.

**Growth:** Learned Python and Gemini API integration, PDF text extraction using PyMuPDF, structured JSON generation and validation of AI-generated information against original documents.

**Next:** Improve the Gemini prompt to distinguish company technologies from candidate skills, make JSON output more consistent, add source quotes for verification and test the extractor on the remaining two notices: Relinns and Solitaire Infosys.