# Week 02: AI Placement Notice Extractor

## What I built this week

- Updated `docs/spec.md` with project requirements and expected behaviour.
- Added two golden examples: `evals/golden/ordinary.json` and `evals/golden/awkward.json`.
- Created `docs/test-plan.md` and `tests/test_spec.py` to define expected behaviour and test cases.
- Added project boundaries, including what the initial demo will and will not handle.
- Documented failure behaviour for six cases: invalid files, field parsing failures, model API unavailability, rate limits, invalid JSON and inputs exceeding the context limit.
- Added the Model plan covering Gemini 3.5 Flash-Lite, token usage, estimated cost, caching and rule-based processing.

**Evidence:**
- `f39f3c2` — Day 6 specification and golden examples.
- `b390a41` — Day 7 test specifications and test plan.
- `2c28d4a` — Day 8 project boundaries.
- `0864fe4` — Day 9 failure behaviour and Model plan.

## What broke, and what I did about it

- The initial specification and test plan had different expectations about multiple job roles in one notice. I moved multiple-role support outside the initial demo scope.
- The model can return incomplete or incorrect information. I documented expected failure responses and flags in `docs/spec.md`.

## What I got wrong

- I initially considered multiple-role extraction part of the initial demo. Later, I decided to keep the first version focused on one role per notice.

## Where the model was confidently wrong

- In the Avisoft extraction, Gemini treated company technology information such as Java, .NET, Python, PHP and JavaScript as candidate required skills.
- I caught this by comparing the extracted output with the original placement notice and documented the issue in `docs/error_analysis.md`.

## Blocked

- Independent review of `docs/spec.md` by a member from another track is pending.
- Feedback from the project owner and one alumnus or senior in tech is pending.

## Help I gave

No confirmed cohort assistance to report this week.

## Growth

- Improved my understanding of writing testable project requirements.
- Learned to define project boundaries and document failure behaviour.
- Practised comparing model outputs against source documents instead of trusting extracted information directly.

## Next week

- Complete the independent specification review.
- Make at least one improvement based on the review.
- Record the question count and review feedback in `docs/decisions.md`.
- Record the owner's and senior's replies, or "No reply".
- Continue implementation and testing.

## AI draft → my changes

**Drafted with:** ChatGPT, used to organise my project progress into the official weekly-update format.

**What I changed, and why (at least two changes):**
1. Added actual commit hashes so the work can be verified in the repository.
2. Kept peer review and external feedback marked as pending because these activities have not been completed yet.

**What the AI got wrong or missed here:**

The earlier draft did not follow the exact official SynKUp weekly-update headings. I corrected the structure to match the official template.

**The one line in this file I would defend hardest:**

The extractor should report missing or unclear information instead of guessing.