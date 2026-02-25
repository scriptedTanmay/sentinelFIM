import os
import json
from core.hashing import calculate_hash
from config import MONITOR_DIR, BASELINE_FILE

def create_baseline():

    baseline = {}

    for root, dirs, files in os.walk(MONITOR_DIR):

        for file in files:

            path = os.path.join(root, file)
            file_hash = calculate_hash(path)

            if file_hash:
                baseline[path] = file_hash

    with open(BASELINE_FILE, "w") as f:
        json.dump(baseline, f, indent=4)

    print("[SentinelFIM] Baseline created")


def load_baseline():

    if not os.path.exists(BASELINE_FILE):
        return {}

    with open(BASELINE_FILE, "r") as f:
        return json.load(f)