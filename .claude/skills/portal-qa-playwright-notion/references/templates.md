# Templates

## Defect row
Summary: <short, specific, no PII>
Severity / Status / Feature / Viewports / Found on / Scenario IDs
Steps: 1. … 2. … 3. …
Actual: <what happened, with URL/HTTP code/console text>
Expected: <per scenario ID or design; say "unclear" if unclear>
Evidence: <viewports, network log, what you checked in the DOM, caveats such as "may be a staging config issue; needs confirmation">

## Test-case row
Scenario ID | Result | Viewports | Actual/Evidence (1–2 lines) | Defect link | Blocker label

## Defect summary page (Notion)
Intro line (environment, dates, viewports, source sheet) → "At a glance" (totals; open/fixed/not-a-defect counts) → red callout for any Blocker with likely root cause and "check production before treating as an outage" → tables per severity (ID linked, Area, Status, Summary) → Fixed / Not a defect → Notes (screenshots location, not covered, status definitions). Link IDs as `https://app.notion.com/p/<page-id>`.

## Final close-out message
Totals (add up!), defect counts by severity, state-restored confirmation, what was not covered and why, link(s), confidence and the weakest assumption.
