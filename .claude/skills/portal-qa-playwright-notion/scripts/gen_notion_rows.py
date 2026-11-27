#!/usr/bin/env python3
"""Build notion-create-pages `pages` JSON for the Test Cases DB.
Usage: gen_notion_rows.py scenarios.json results.json [--flow NAME] [--out rows.json]
results.json: {"<scenario id>": {"result": "Pass|Fail|Partial|Not tested|Blocked", "blocker": "ACCOUNT|...", 
               "viewports": ["1440","768","390"], "evidence": "...", "defects": ["D12"]}}
Scenarios without a result are emitted as Not tested. Property names follow references/notion-schemas.md;
edit PROP if your database differs. Emits <=100 pages per file chunk (Notion limit per call).
"""
import argparse, json
PROP = dict(title="Scenario ID", flow="Feature/Flow", scenario="Scenario", expected="Expected",
            result="Result", blocker="Blocker label", viewports="Viewports tested", evidence="Actual/Evidence")
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("scenarios"); ap.add_argument("results")
    ap.add_argument("--flow"); ap.add_argument("--out", default="rows.json"); a = ap.parse_args()
    sc = json.load(open(a.scenarios)); res = json.load(open(a.results))
    pages = []
    for s in sc:
        if a.flow and s["flow"] != a.flow: continue
        r = res.get(s["id"], {})
        props = {PROP["title"]: s["id"], PROP["flow"]: s["flow"], PROP["scenario"]: s["scenario"][:1900],
                 PROP["expected"]: s["expected"][:1900], PROP["result"]: r.get("result", "Not tested")}
        if r.get("blocker"): props[PROP["blocker"]] = "BLOCKED: " + r["blocker"].replace("BLOCKED:", "").strip()
        if r.get("viewports"): props[PROP["viewports"]] = json.dumps(r["viewports"])
        if r.get("evidence"): props[PROP["evidence"]] = r["evidence"][:1900]
        pages.append({"properties": props})
    for i in range(0, len(pages), 100):
        json.dump(pages[i:i+100], open(a.out.replace(".json", f"_{i//100+1}.json"), "w"), indent=1, ensure_ascii=False)
    print(f"{len(pages)} rows in {(len(pages)+99)//100} file(s)")
if __name__ == "__main__": main()
