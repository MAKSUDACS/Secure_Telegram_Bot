
import psutil
import platform
from datetime import datetime


def get_system_info():
    """Collect basic system information."""

    cpu_usage = psutil.cpu_percent(interval=0.5)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("/" if platform.system() != "Windows" else "C:\\")

    info = {
        "system": platform.system(),
        "platform": platform.platform(),
        "processor": platform.processor() or "Unknown",
        "cpu_usage": cpu_usage,
        "ram_total": round(memory.total / (1024 ** 3), 2),
        "ram_used": round(memory.used / (1024 ** 3), 2),
        "ram_percent": memory.percent,
        "disk_total": round(disk.total / (1024 ** 3), 2),
        "disk_used": round(disk.used / (1024 ** 3), 2),
        "disk_percent": disk.percent,
        "checked_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }

    return info


def format_system_info():
    """Format system information for Telegram."""

    info = get_system_info()

    return (
        "🖥️ SYSTEM MONITOR\n\n"
        f"Operating System: {info['system']}\n"
        f"Processor: {info['processor']}\n\n"
        f"CPU Usage: {info['cpu_usage']}%\n"
        f"RAM Usage: {info['ram_used']} / {info['ram_total']} GB "
        f"({info['ram_percent']}%)\n"
        f"Disk Usage: {info['disk_used']} / {info['disk_total']} GB "
        f"({info['disk_percent']}%)\n\n"
        f"Last Checked: {info['checked_at']}"
    )
