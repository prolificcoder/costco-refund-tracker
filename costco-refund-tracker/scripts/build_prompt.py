"""Fill in the scheduled task prompt. Usage: build_prompt.py <artifact-slug> <IANA time zone>"""
import re,sys
from pathlib import Path
from zoneinfo import ZoneInfo
slug,tz=sys.argv[1:3]
assert re.fullmatch(r'[0-9a-f-]{36}',slug),'slug must be the artifact UUID'
ZoneInfo(tz)
root=Path(__file__).resolve().parent.parent
code=(root/'scripts/check.py').read_text().strip().replace('America/New_York',tz)
print((root/'assets/task-prompt.txt').read_text().replace('{{SLUG}}',slug).replace('{{CHECK_PY}}',code))
