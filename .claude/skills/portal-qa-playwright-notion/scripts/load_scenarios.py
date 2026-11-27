#!/usr/bin/env python3
"""Normalise a scenario file (xlsx/csv/json) to scenarios.json.
Usage: load_scenarios.py <file> [--sheet NAME] [--map id=Col,flow=Col,...] [--out scenarios.json]
Prints total and per-flow counts, detected mapping, and data-quality warnings.
Read untrusted files with: python3 -I load_scenarios.py ...
"""
import argparse, csv, json, re, sys, collections

GUESS = {
    "id": ["scenario id", "test id", "id", "case id", "ref", "tc id"],
    "flow": ["feature", "flow", "page", "area", "module", "section", "category"],
    "scenario": ["scenario", "test case", "title", "name", "description", "test"],
    "steps": ["steps", "test steps", "procedure", "how to test"],
    "expected": ["expected result", "expected", "expected behaviour", "expected behavior", "acceptance criteria"],
    "preconditions": ["preconditions", "precondition", "account", "test data", "data required", "account requirements", "setup"],
}

def norm(s): return re.sub(r"\s+", " ", str(s or "")).strip().lower()

def read_rows(path, sheet):
    if path.lower().endswith((".xlsx", ".xlsm")):
        import openpyxl
        wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
        ws = wb[sheet] if sheet else wb.worksheets[0]
        rows = [list(r) for r in ws.iter_rows(values_only=True)]
    elif path.lower().endswith(".csv"):
        with open(path, newline="", encoding="utf-8-sig") as f:
            rows = list(csv.reader(f))
    elif path.lower().endswith(".json"):
        data = json.load(open(path))
        if data and isinstance(data[0], dict):
            hdr = list(data[0].keys())
            rows = [hdr] + [[d.get(h) for h in hdr] for d in data]
        else:
            rows = data
    else:
        sys.exit("Unsupported file type (use xlsx, csv or json)")
    # header row = first row with >=3 non-empty cells
    for i, r in enumerate(rows):
        if sum(1 for c in r if c not in (None, "")) >= 3:
            return [str(c or "").strip() for c in r], rows[i + 1:]
    sys.exit("No header row found")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file"); ap.add_argument("--sheet"); ap.add_argument("--map", default="")
    ap.add_argument("--out", default="scenarios.json")
    a = ap.parse_args()
    hdr, rows = read_rows(a.file, a.sheet)
    override = dict(kv.split("=", 1) for kv in a.map.split(",") if "=" in kv)
    mapping = {}
    for field, names in GUESS.items():
        if field in override: mapping[field] = override[field]; continue
        for h in hdr:
            if norm(h) in names: mapping[field] = h; break
    idx = {f: hdr.index(h) for f, h in mapping.items() if h in hdr}
    out, warn, seen = [], [], collections.Counter()
    for n, r in enumerate(rows, 1):
        if not any(c not in (None, "") for c in r): continue
        g = lambda f: str(r[idx[f]]).strip() if f in idx and idx[f] < len(r) and r[idx[f]] is not None else ""
        item = {k: g(k) for k in GUESS}
        item["extra"] = {h: str(r[i]) for i, h in enumerate(hdr) if h not in mapping.values() and i < len(r) and r[i] not in (None, "")}
        if not item["id"]: item["id"] = f"ROW{n}"; warn.append(f"row {n}: no ID, assigned {item['id']}")
        if not item["expected"]: warn.append(f"{item['id']}: empty expected result")
        seen[item["id"]] += 1
        out.append(item)
    warn += [f"duplicate ID {k} x{v}" for k, v in seen.items() if v > 1]
    json.dump(out, open(a.out, "w"), indent=1, ensure_ascii=False)
    flows = collections.Counter(i["flow"] or "(none)" for i in out)
    print(f"Detected mapping: {mapping}")
    print(f"Total scenarios: {len(out)}  ->  {a.out}")
    for f, c in flows.items(): print(f"  {f}: {c}")
    for w in warn[:30]: print("WARN", w)
    if len(warn) > 30: print(f"... {len(warn)-30} more warnings")
    missing = [f for f in ("id", "scenario", "expected") if f not in idx]
    if missing: print("MISSING required columns:", missing, "- pass --map")

if __name__ == "__main__": main()
