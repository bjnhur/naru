import json
import sys
from pathlib import Path
record = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
lines = []
for key in sorted(record['labels']):
    lines.append(key + '=' + record['labels'][key])
print(json.dumps(lines, ensure_ascii=False))
