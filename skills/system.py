import platform
from datetime import datetime

def get_system_info() -> str:
    return f"Operating System: {platform.system()} {platform.release()}"

def get_time() -> str:
    return f"Current time is {datetime.now().strftime('%H:%M:%S')}"

def get_date() -> str:
    return f"Today's date is {datetime.now().strftime('%Y-%m-%d')}"
