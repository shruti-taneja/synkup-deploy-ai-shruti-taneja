# TEST PLAN: what you test, how, and what "pass" means

> **Use AI, and use your brain.** This file was drafted with AI and reviewed against my placement notice examples and project files.
>
> - Claims are linked to evidence in the repository.
> - Expected values in the golden examples are prepared from the original placement notices and reviewed against their extracted text.
> - This is the initial test plan for Day 7. More test levels will be added later.

**Runs on:** Local machine using `python -m pytest`. GitHub Actions CI is not configured yet.  
**Last test run:** 8 December 2026 — `python -m pytest tests/test_spec.py -v` — 3 xfailed. Day 7 changes are not committed yet.

## 1. What you test at each level

| **Level** | **What it proves** | **Where** | **How many** | **Who runs it** |
| :--- | :--- | :--- | :--- | :--- |
| Requirement tests | The three selected requirements from the spec are checked. | `tests/test_spec.py` | 3 (xfail) | I run them using pytest. |
| Unit tests | Each component performs its individual task correctly. | `tests/` | Not started | I will run them using pytest. |
| Shape tests | Invalid model output is not accepted. | `tests/` | Not started | I will run them using pytest. |
| Evals | Extracted output is compared with expected output from real notices. | `evals/golden/` | 2 golden examples | I will review them manually for now. |
| Failure tests | The tool handles the failure cases defined in the spec. | `tests/test_failures.py` | Not started | I will run them using pytest. |
| Regression tests | Previously fixed extraction mistakes do not return. | `tests/` | Not started | I will run them using pytest. |

## 2. Requirement → test

| **Spec line** | **Test name** | **Status (xfail or pass)** |
| :--- | :--- | :--- |
| If salary is missing, `salary_package` must be `null` and the output must include `salary_missing`. | `test_missing_salary_returns_null_and_flag` | xfail |
| All four job roles in the uEngage notice must appear in the output. | `test_all_four_job_roles_are_extracted` | xfail |
| Company technology must not be treated as candidate-required skills. | `test_company_technology_is_not_required_skills` | xfail |

## 3. Eval set

1. **Number of cases:** 2 golden examples.
2. **How they were chosen:**
   - Normal case: uEngage notice with four different internship roles.
   - Awkward case: Avisoft notice with missing job role and deadline, separate stipend and salary information, and company technology that could be mistaken for required skills.
3. **Expected values:** Prepared using the original placement notices and reviewed against their extracted text. The examples are saved in `evals/golden/ordinary.json` and `evals/golden/awkward.json`.
4. **What I do not test yet:** All five placement notices, every possible PDF format, model outages, invalid model responses, and exact accuracy across all nine output fields.

## 4. Pass criteria for release

For the initial version:

- All three requirement tests must eventually pass without xfail.
- Missing salary must return `null` with the `salary_missing` flag.
- Missing information must not be invented.
- All four uEngage roles must be extracted.
- Company technology must not be incorrectly listed as candidate-required skills.
- Internship stipend and post-internship salary must remain separate.

Full eval accuracy targets will be decided after a larger evaluation set is prepared.

## 5. Known gaps

- The three requirement tests are currently marked xfail because the expected behaviours are not yet implemented or finalized.
- The tests currently use hardcoded example values; they do not yet call the Gemini extractor.
- Only two golden examples are available.
- The final representation of multiple roles is still an OPEN decision.
- Automated GitHub Actions testing is not configured yet.

These gaps are acceptable for the initial Day 7 test plan because the purpose is to make important requirements specific and testable. They must be addressed as the project develops.

---

## AI draft → my changes

- **Drafted with:** ChatGPT, using the official SynKUp test-plan template and my project details.
- **What I changed, and why:**
  - Added the uEngage and Avisoft examples because they represent normal and awkward placement notices from my actual project.
  - Added the salary-missing rule with `null` and `salary_missing` as required by the EXTRACT track.
- **What the AI got wrong or missed here:** The initial test examples were hardcoded and did not execute the actual Gemini extractor. They need improvement later.
- **The one line in this file I would defend hardest:** Missing salary must return `null` with the `salary_missing` flag because missing salary must be clearly identifiable rather than silently omitted or invented.
