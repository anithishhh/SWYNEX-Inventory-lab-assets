"""Build the lab asset register. Usage: python3 build_register.py [data.csv owners.csv out.csv]"""
import csv, sys
from collections import Counter
FIELDS=["event_id","asset","service","severity","event_type","decision"]

def read(path, cols):
    with open(path, newline="", encoding="utf-8-sig") as f:
        r=csv.DictReader(f); rows=list(r)
    if not rows: raise ValueError(f"{path}: no records")
    missing=[c for c in cols if c not in (r.fieldnames or [])]
    if missing: raise ValueError(f"{path}: missing columns {missing}")
    for n,row in enumerate(rows,2):
        for c in cols:
            if not (row[c] or "").strip(): raise ValueError(f"{path} line {n}: empty {c}")
    return rows

def build(data, owners, out):
    events=read(data,FIELDS); own=read(owners,["asset","owner","data_label"])
    ids=[e["event_id"] for e in events]
    if len(ids)!=len(set(ids)): raise ValueError("duplicate event_id")
    supplied={e["asset"] for e in events}; lookup={o["asset"]:o for o in own}
    if len(lookup)!=len(own): raise ValueError("duplicate asset in owners file")
    extra=sorted(set(lookup)-supplied); unowned=sorted(supplied-set(lookup))
    if extra: raise ValueError(f"assets not in supplied data: {extra}")
    if unowned: raise ValueError(f"assets without owner: {unowned}")
    result=[]
    for a in sorted(supplied):
        ev=[e for e in events if e["asset"]==a]; sev=Counter(e["severity"] for e in ev)
        result.append({"asset":a,"owner":lookup[a]["owner"],"owner_source":lookup[a]["data_label"],
          "services_observed":"; ".join(sorted({e["service"] for e in ev})),"event_count":len(ev),
          "low":sev["low"],"medium":sev["medium"],"high":sev["high"]})
    with open(out,"w",newline="") as f:
        w=csv.DictWriter(f,result[0].keys()); w.writeheader(); w.writerows(result)
    return result

if __name__=="__main__":
    a=sys.argv[1:] or ["practice-data.csv","synthetic-owners.csv","asset-register.csv"]
    try: print(f"OK: {len(build(*a))} assets written to {a[2]}")
    except (ValueError,OSError) as e: sys.exit(f"REJECTED: {e}")
