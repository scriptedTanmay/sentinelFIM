from watchdog.events import FileSystemEventHandler
import os

from core.hashing import calculate_hash
from core.baseline import load_baseline
from core.logger import log_event
from detection.ransomware_detector import detect_ransomware
from detection.suspicious_files import check_suspicious


class SentinelMonitor(FileSystemEventHandler):

    def on_created(self, event):

        if event.is_directory:
            return

        filepath = event.src_path

        log_event(f"[ALERT] File created: {filepath}")

        check_suspicious(filepath)
        detect_ransomware()


    def on_deleted(self, event):

        if event.is_directory:
            return

        log_event(f"[ALERT] File deleted: {event.src_path}")


    def on_modified(self, event):

        if event.is_directory:
            return

        filepath = event.src_path

        baseline = load_baseline()

        if os.path.exists(filepath):

            new_hash = calculate_hash(filepath)

            if filepath in baseline:

                if baseline[filepath] != new_hash:

                    log_event(f"[ALERT] File modified: {filepath}")
                    detect_ransomware()