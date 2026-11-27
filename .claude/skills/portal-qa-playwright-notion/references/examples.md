# Sanitised examples

## Good defect
Summary: Success and error toasts do not auto-dismiss and cover the Save button
Steps: 1. Open Account settings > Edit. 2. Save a change. 3. Wait 10 s, then try to press Save again.
Actual: toast stays until the X is pressed and overlaps the Save button on mobile (390).
Expected: auto-dismiss after a few seconds (scenario ID).
Status: Needs confirmation (timeout is a product decision).

## Good "root cause" callout
"Password login fails on staging: after auth returns 201, the portal calls https://<main-site-host>/portal/api/auth/session/start, which the browser blocks with CORS. The page still says 'Incorrect email or password'. The Stripe return 404 uses the same host mismatch. Likely staging config; check production before treating either as live."

## Good retraction
"I withdraw the 'tab shows wrong date' defect: it was hydration timing; with a wait it renders correctly."

## Good flow check-in
Flow: Billing — 31 scenarios (Pass 14 / Fail 3 / Partial 4 / Blocked 9 / Not tested 1). Defects: D28 Minor, D29 Minor, D30 Major. Observations: Stripe return lands on a 404; card restored (last four and expiry verified). Confidence 85%. Questions: (1) … default: …

## Good duplicate-review result
"Reviewed all ~290 rows. 26 of my 36 open defects already exist (e.g. avatar 404, 'Invalid Date' dates). Added 10 as new (one P1, one P2, eight P3). One may partly duplicate a Done row; flagged in the row. Priority mapped by me. Confidence 88%; weakest point: matched a few on headline only."
