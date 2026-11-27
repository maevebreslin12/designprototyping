# Duplicate review procedure
1. `notion-fetch` the target database (URL may include a view id; the view is a filter, not the full table). Note schema, priority scale, views.
2. Read every row: `notion-query-data-sources` SQL, select url, Problem, page/flow, status, priority, reporter, first ~150 chars of steps/comments; `ORDER BY` a stable column; page with `LIMIT 100 OFFSET n` until `has_more` is false. Include Done/Expected-behaviour rows: they tell you the team already decided.
3. For each of your defects compare **symptom + page/flow + environment**, not title words. Classify:
   - Duplicate: same symptom, same page. Skip, cite the matching row.
   - Possible duplicate: same area but different screen or maybe already fixed. Add only if it adds information, and say so in Notes and Comments (link/quote the related row), or ask.
   - New: nothing similar.
4. Present the table (my ID, summary, verdict, matching row) before writing if the user has not already authorised adding. If they said "add any new non-duplicates", proceed after classifying.
5. Write only the non-duplicates. Use the database's property names and priority scale. Exclude any PII. Set Reporter to the requester only if that option exists.
6. Report: counts (duplicates / added / possible duplicates), which rows may be wrong, mapping choices (priority), what was not copied (e.g. screenshots), and a confidence rating naming the weak spot (matched on headline only, long rows truncated).
Watch for shared root causes (same 404 asset, same host mismatch): link them rather than duplicating.
