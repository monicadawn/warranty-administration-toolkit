"""Offline review toolkit. No external calls."""
import csv,json,argparse
from decimal import Decimal
def analyze(rows):
    seen=set(); exceptions=[]
    for r in rows:
        k=r['claim_id']
        if not k or k in seen or not r['contract_id']: raise ValueError('Duplicate or missing claim identity')
        seen.add(k)
        a,b=Decimal(r['claim_paid']),Decimal(r['ledger_paid'])
        if not a.is_finite() or not b.is_finite(): raise ValueError('Invalid amount')
        reasons=[]
        if a!=b: reasons.append('payment_difference')
        if r['contract_status'] not in ('active','cancelled','expired'): reasons.append('unknown_status')
        elif r['contract_status']!='active': reasons.append('review_coverage_timing')
        if reasons: exceptions.append(dict(claim_id=k,reasons=reasons))
    return dict(claims=len(rows),exception_count=len(exceptions),exceptions=exceptions)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('input'); a=p.parse_args()
    with open(a.input,encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
    print(json.dumps(analyze(rows),indent=2))
if __name__=='__main__': main()
