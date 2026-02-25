from datetime import datetime
from config import LOG_FILE


def log_event(message):

    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    log_message = f"[{time}] {message}"

    with open(LOG_FILE, "a") as f:
        f.write(log_message + "\n")

    print(log_message)