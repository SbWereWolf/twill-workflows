"""Verify a release manifest. Does not prove semantic correctness."""
from pathlib import Path
import argparse,hashlib,json
p=argparse.ArgumentParser();p.add_argument('root',nargs='?',type=Path,default=Path(__file__).resolve().parents[1]);a=p.parse_args()
r=a.root.resolve();bad=[];n=0
for line in (r/'SHA256SUMS').read_text().splitlines():
 h,name=line.split('  ',1);f=(r/name).resolve();n+=1
 if not f.is_relative_to(r) or not f.is_file() or hashlib.sha256(f.read_bytes()).hexdigest()!=h:bad.append(name)
print(json.dumps({'files':n,'mismatches':bad,'passed':not bad},indent=2));raise SystemExit(bool(bad))
