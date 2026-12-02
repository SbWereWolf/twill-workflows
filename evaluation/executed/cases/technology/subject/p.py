import json,sys
from pathlib import Path
c=json.loads(Path(__file__).with_name('capabilities.json').read_text())
fmt=sys.argv[1]
print('supported '+fmt if fmt in c['formats'] else 'unsupported '+fmt)
raise SystemExit(0 if fmt in c['formats'] else 2)
