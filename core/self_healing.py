from core.health_monitor import get_health
from security.audit_log import log_event

def heal():
    h = get_health()
    if h["status"] == "CRITICAL":
        action = "RESTART_HEAVY_SERVICES + CLEAR_CACHE"
    elif h["status"] == "WARNING":
        action = "CLEAR_CACHE + REDUCE_LOAD"
    else:
        action = "NO_ACTION_NEEDED"
    log_event(f"{h['status']} CPU={h['cpu']}% RAM={h['ram']}% -> {action}")
    return {**h, "action": action}

if __name__ == "__main__":
    print(heal())
