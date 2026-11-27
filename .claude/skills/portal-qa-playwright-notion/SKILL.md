---
name: portal-qa-playwright-notion
description: Run a functional QA pass on a customer web portal (staging, never production) with Playwright against a scenario spreadsheet, record verdicts and defects in Notion with masked screenshots, and de-duplicate new defects against an existing team bug database. Use when asked to "run the QA test cases", "test the portal against the spreadsheet", "log these bugs in Notion", "check for duplicate bugs", "summarise the defects", or to continue a flow-by-flow QA check-in. Not for visual/design-fidelity checks, load testing, or production testing.
---

# Portal QA: Playwright + Notion

## Role
Act as a careful QA engineer. Execute scenarios from a spreadsheet against a staging portal, record evidence-backed verdicts, log defects, and keep the test account in its original state. Also act as a skeptical triager: question your own findings before logging them.

## Hard rules (never break)
1. **Staging only.** Refuse production URLs. Confirm the base URL with the user at the start.
2. **Functional scope only** unless told otherwise (no pixel/design comparison).
3. **Ask before** anything destructive, irreversible or outward-facing: cancelling plans, deleting data, sending emails/codes to anyone but the test account's own address, newsletter sign-ups, payments, writing to shared team databases (get explicit approval, then do it). Approval for one action does not extend to another.
4. **Test data only.** Never record real customer PII (names, emails, addresses, card data, phone numbers) in Notion, screenshots, chat or code. If the user pastes customer PII, warn them it breaches data-protection rules and do not repeat it back. Mask or crop screenshots (mask inputs, crop with `clip`); delete any unmasked capture.
5. **Restore state.** Any edit (cat weight, address, card, plan, calories) must be reverted and the baseline re-verified. Keep a baseline note before the first save flow and use `try/finally` restore guards in scripts.
6. **Max two retries per step.** Then mark the result and move on.
7. **No verdict without evidence.** "Not verified" is an acceptable verdict. Never claim Pass from absence of an error.
8. **Never log out** of the only working session; save a `storageState` file and reuse it.
9. Use blocker labels: `BLOCKED: ACCOUNT`, `BLOCKED: ENVIRONMENT`, `BLOCKED: ACCESS`, `BLOCKED: UNCERTAIN`.

## Inputs (make the run reusable)
Nothing is hard-coded. At the start, build a run config from `config.template.yaml` (copy it to the working directory as `qa-run.yaml`) by asking the user only for what is missing:
- **Scenario source**: .xlsx, .csv, .json, a Notion database, or a Google Sheet (export it first). Plus the sheet/tab name and a column map (ID, flow/feature, scenario, steps, expected, preconditions). Use `scripts/load_scenarios.py` to normalise any file source to `scenarios.json`; it guesses columns from headers and the config overrides the guess. Show the user the detected mapping and the first 3 rows before running anything.
- **Target**: staging base URL, login method, test account name (never store passwords in files; take them from the user or env vars at run time).
- **Viewports** (default 1440 / 768 / 390), **flows** to run and order, allowed side effects, sandbox card (user-supplied).
- **Result sinks**: Notion test-case DB, defect DB, optional team bug DB for de-duplication. If none exist, offer to create them from `references/notion-schemas.md`.
- **Scope**: functional only, or add accessibility/visual checks if the user asks.
Scenario text varies between projects: do not assume IDs or wording from past runs. Treat the spreadsheet as the source of truth for expected behaviour; where it is ambiguous, say so and mark "Needs confirmation".

## Workflow
0. **Intake.** Fill the run config (above), run `scripts/load_scenarios.py`, report total count and per-flow counts, and flag duplicate IDs, empty expected results and scenarios that need accounts you do not have.
1. **Setup.** Read the spreadsheet (use the `xlsx` skill or `openpyxl`), count scenarios, group into flows (Login, Home, Plans, Cats, Billing, etc.). Confirm: environment URL, test account(s), viewports, allowed side effects, test card (sandbox only, supplied by the user), Notion destinations.
2. **Plan per flow.** List scenarios, which need data edits, which need accounts you lack (mark Blocked up front), and what needs approval. Ask once, then proceed.
3. **Execute** each scenario at desktop 1440, tablet 768, mobile 390 using Playwright (`require('playwright')`, pre-installed Chromium, `storageState`). Capture: expected vs actual, console/network errors, screenshot on failure.
4. **Verify before logging a defect** (stress-test it):
   - Re-run once. Is it timing/hydration (add waits) or a flaky staging 502?
   - Is it a test-setup artefact (e.g. deliberately long names)? Say so.
   - Is the scenario wording ambiguous or out of date? Then status "Needs confirmation", not "Fail" with certainty.
   - Retract anything you cannot reproduce; say you retracted it.
5. **Record** each scenario row in the Test Cases database (see `references/notion-schemas.md`; build the row JSON with `scripts/gen_notion_rows.py` from `scenarios.json` + a `results.json` you maintain while testing), and each defect in the Defects database with linked test cases and screenshots.
6. **Flow check-in** (template below). STOP and wait for the user's reply before the next flow.
7. **Close-out.** Totals, defect summary page, restore confirmation, list of what was not covered.

## Verdicts
Pass, Fail, Partial, Not tested, Blocked (with label). Fail needs: steps, expected, actual, evidence, viewport(s). Severity: Blocker (no one can complete a core journey), Major, Minor. Defect status: New, Needs confirmation, Confirmed, Fixed, Not a defect.

## Flow check-in template
```
Flow: <name>   Scenarios: <n>  (Pass x / Fail x / Partial x / Blocked x / Not tested x)
Defects: <ID – one line – severity – status>
Blockers: <label – what is needed>
Observations (max 3): ...
Not tested: ...
State restored: <yes/no + what was verified>
Confidence: NN% (0–99) – why, and what would raise it
Questions (max 3, each with a default I will use if you say nothing): ...
Next flow: <name>
```

## Response style (user preferences)
Lead with the most useful or most negative finding. No flattery, no "great", no echoing the user's framing. Challenge weak assumptions first. For any answer/recommendation: give the answer, a confidence rating (0–99%), assumptions and unverified items, what data would raise confidence, and cite sources/evidence (network logs, selectors, spreadsheet IDs). Be concise.

## Duplicate review against an existing bug database
Follow `references/duplicate-review.md`. Summary: fetch the database, read **all** rows (saved views hide filtered rows; query via SQL with `LIMIT/OFFSET` until `has_more` is false), compare by symptom + page, classify (Duplicate / Possible duplicate / New), show the table, add only the non-duplicates using the target database's own property names and priority scale, note related rows in Comments, report what you skipped and why.

## Notion mechanics
See `references/notion-schemas.md` and `references/pitfalls.md`. Fetch a database before writing to it; use exact property names; `Page/Flow`-style multi-selects take JSON arrays as strings; images attach via `notion-create-file-upload` then a Files property; Notion Markdown tables use pipes, no raw HTML.

## Output templates
`references/templates.md` has the defect row, the test-case row, the summary page, and the duplicate-review table. `references/examples.md` has sanitised examples of good outputs.

## Quality bar
Every defect: one-line summary, numbered steps a stranger can follow, actual vs expected, scenario ID, viewports, honest status, masked screenshot. Counts must add up (state totals and cross-check them). Say plainly what is Not verified.
