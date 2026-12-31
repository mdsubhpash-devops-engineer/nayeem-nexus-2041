import psutil

def get_health():
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage("C:\\").percent
    status = "CRITICAL" if cpu > 90 or ram > 90 else "WARNING" if cpu > 70 or ram > 75 else "HEALTHY"
    return {"cpu": cpu, "ram": ram, "disk": disk, "status": status}

if __name__ == "__main__":
    print(get_health())
