import os
from core.logger import log_event

suspicious_extensions = [
    ".exe",
    ".bat",
    ".cmd",
    ".ps1",
    ".vbs"
]


def check_suspicious(filepath):

    ext = os.path.splitext(filepath)[1]

    if ext.lower() in suspicious_extensions:

        log_event(f"[WARNING] Suspicious file detected: {filepath}")