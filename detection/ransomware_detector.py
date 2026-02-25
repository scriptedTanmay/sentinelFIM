from config import RANSOMWARE_THRESHOLD
from core.logger import log_event

change_counter = 0

def detect_ransomware():

    global change_counter

    change_counter += 1

    if change_counter >= RANSOMWARE_THRESHOLD:

        log_event("[CRITICAL] Possible ransomware activity detected")
        change_counter = 0