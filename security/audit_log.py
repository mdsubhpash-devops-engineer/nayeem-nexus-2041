from datetime import datetime

def log_event(event):
    line = f"{datetime.now().isoformat()} | {event}"
    with open("audit.log", "a", encoding="utf-8") as f:
        f.write(line + "\n")
    return line
