import json
from pathlib import Path

jsdata = Path(__file__).with_name('plc.json').read_text(encoding='utf-8')

obj = json.loads(jsdata)





print(str(obj['plc_ip']))
