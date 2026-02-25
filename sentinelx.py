import time
import os
from watchdog.observers import Observer

from config import MONITOR_DIR, BASELINE_FILE
from core.baseline import create_baseline
from core.monitor import SentinelMonitor


print("Starting SentinelFIM...")

if not os.path.exists(BASELINE_FILE):
    print("Creating baseline...")
    create_baseline()

event_handler = SentinelMonitor()

observer = Observer()
observer.schedule(event_handler, MONITOR_DIR, recursive=True)

observer.start()

print("SentinelFIM is now monitoring files...")

try:
    while True:
        time.sleep(1)

except KeyboardInterrupt:
    observer.stop()

observer.join()