# Notion schemas (create or reuse)

## Test Cases database
Properties: Scenario ID (title), Feature/Flow (select), Scenario (text), Expected (text), Result (select: Pass/Fail/Partial/Not tested/Blocked), Blocker label (select), Viewports tested (multi-select 1440/768/390), Actual/Evidence (text), Defects (relation to Defects), Tested on (date).
Generate rows from the spreadsheet with a script (one `gen_*_rows.py` per flow) rather than by hand; batch up to 100 pages per `notion-create-pages` call.

## Defects database
Properties: Summary (title), Defect ID (text, D1…), Feature (select), Severity (Blocker/Major/Minor), Status (New/Needs confirmation/Confirmed/Fixed/Not a defect), Steps to reproduce, Actual, Expected, Evidence, Viewports, Found on (date), Test cases (relation), Screenshots (files).

## Typical external team bug database (check each time, it differs)
Seen: Problem (title), Page/Flow (multi-select), Priority (multi-select P1/P2/P3/Design issue…), Status (status group), Reporter/Assignee (select), Steps to reproduce, Comments, Test conditions, Notes, Media (files). Map your fields: Summary→Problem, Actual+Expected→Comments, Evidence→Test conditions, Defect ID/source→Notes. Map severity to the database's own scale (Blocker→P1, Major→P2, Minor→P3) and say you did. Default Status to the "not started" option.

## Creating pages
- Always `notion-fetch` the database first, use its `collection://` id as `data_source_id`.
- Outside a database the only property is `title`. Without a named destination use `creation_mode: "draft"` (private) and tell the user.
- Updates: `notion-update-page`. File upload: `notion-create-file-upload`, send the bytes with curl multipart, then set the Files property to the upload id.
