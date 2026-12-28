"""Simple system health checker (standard library only)."""
import os
import platform
import shutil
from datetime import datetime

DISK_LIMIT = 80  # warn when disk usage goes above this percent
LOG_FILE = "health.log"


def get_disk_usage(path=os.path.abspath(os.sep)):
    """Return used disk space as a percentage."""
    total, used, _ = shutil.disk_usage(path)
    return round(used / total * 100, 1)


def build_report():
    """Collect system details and return them as text."""
    disk = get_disk_usage()
    status = "WARNING" if disk > DISK_LIMIT else "OK"
    lines = [
        f"Time      : {datetime.now():%Y-%m-%d %H:%M:%S}",
        f"System    : {platform.system()} {platform.release()}",
        f"Hostname  : {platform.node()}",
        f"Python    : {platform.python_version()}",
        f"CPU cores : {os.cpu_count()}",
        f"Disk used : {disk}% ({status})",
    ]
    return "\n".join(lines)


def save_report(report):
    """Append the report to the log file."""
    with open(LOG_FILE, "a") as file:
        file.write(report + "\n" + "-" * 30 + "\n")


def main():
    report = build_report()
    print(report)
    save_report(report)
    print(f"\nSaved to {LOG_FILE}")


if __name__ == "__main__":
    main()
    