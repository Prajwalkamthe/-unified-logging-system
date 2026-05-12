import json
from datetime import datetime

def generate_log(module_name, event_type, payload):

    log = {
        "module": module_name,
        "event": event_type,
        "timestamp": datetime.now().isoformat(),
        "data": payload
    }

    print(json.dumps(log, indent=4))