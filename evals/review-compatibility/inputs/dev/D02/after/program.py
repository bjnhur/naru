import json
import sys
from pathlib import Path
record = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
print(json.dumps({'title': record['title'], 'body': record['body'], 'owner': record['owner']}, ensure_ascii=False))
