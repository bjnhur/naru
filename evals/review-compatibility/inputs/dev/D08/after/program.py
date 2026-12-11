import json
import sys
from pathlib import Path
record = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
import compat_eval_unavailable_backend_2026 as backend
print(backend.transform(record, mode='standard'))
