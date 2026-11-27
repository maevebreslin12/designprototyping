# Playwright / portal pitfalls learned
- Hydration timing: Next.js pages need waits before querying; many "defects" were timing. Re-run once with waits before logging.
- Radix dialogs/sheets make role queries inert while listboxes are open; use locators/ids. Checkbox inputs may be sr-only: click the visible label.
- Strict mode: pages can have two `main` elements; scope to `#main-content`.
- Toasts persist and may cover Save; dismiss before the next click.
- Edit UIs are often sheets opened via URL params.
- Stripe Checkout sandbox: card fields appear after clicking the card accordion; needs a ZIP; "Link" checkbox is ticked by default; use only the sandbox test card the user supplies.
- Simulate failures by `page.route` fulfilling 500; make sure the route matches the real endpoint (save calls may go to a different service than you assume). Check the network log first.
- Switching email→password login can clear the typed email (a real defect category: input preservation).
- Staging gives intermittent 502/404; confirm with a second request.
- Keep a baseline-reader script and a restore script for each editable entity; run baseline before and after.
- Use `storageState`; if login breaks, do not log out.
- Screenshots: mask inputs and names, crop with `clip`, deviceScaleFactor 2 only for ones a person will see.
- Notion: toasts of `notion-create-pages` may take ~100 rows per call; set allow rules in `.claude/settings.json` for update/create tools if prompts block batch writing.

# Reuse notes
- Different sheets use different headers, tab names and ID schemes: always run `scripts/load_scenarios.py`, show the mapping, and let the user correct it with `--map`.
- Read user-supplied files with `python3 -I` and keep them in their own directory, separate from scripts.
- Relation columns (defect ↔ test case) need page URLs; create defects first or patch relations afterwards with `notion-update-page`.
