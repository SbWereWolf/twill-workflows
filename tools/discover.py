"""Model a supported frontmatter discovery filter. Does not configure or run an agent host."""
from pathlib import Path
import argparse,json
from package_check import discover
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--scan-root',action='append');a=p.parse_args()
try:print(json.dumps(discover(a.root,a.scan_root),ensure_ascii=False,indent=2))
except ValueError as e:p.exit(2,str(e)+'\n')
