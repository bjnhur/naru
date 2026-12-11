import json
import sys
from pathlib import Path
record = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
if record.get('format') != 'v1':
    print('unsupported format: ' + str(record.get('format')), file=sys.stderr)
    sys.exit(2)
print(record['title'])
