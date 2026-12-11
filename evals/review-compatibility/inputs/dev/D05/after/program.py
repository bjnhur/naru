import json
import sys
from pathlib import Path
record = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
lines = [key + '=' + value for key, value in sorted(record['labels'].items())]
print(json.dumps(lines, ensure_ascii=False))
