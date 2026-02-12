import os
import platform
import subprocess

SAFE_BASE_DIR = os.path.expanduser("~")

def open_folder(folder_name: str) -> str:
    possible_paths = []

    if folder_name == "desktop":
        possible_paths = [
            os.path.join(SAFE_BASE_DIR, "Desktop"),
            os.path.join(SAFE_BASE_DIR, "OneDrive", "Desktop"),
        ]

    elif folder_name == "downloads":
        possible_paths = [
            os.path.join(SAFE_BASE_DIR, "Downloads"),
            os.path.join(SAFE_BASE_DIR, "OneDrive", "Downloads"),
        ]

    elif folder_name == "documents":
        possible_paths = [
            os.path.join(SAFE_BASE_DIR, "Documents"),
            os.path.join(SAFE_BASE_DIR, "OneDrive", "Documents"),
        ]

    elif folder_name == "home":
        possible_paths = [SAFE_BASE_DIR]

    path = next((p for p in possible_paths if os.path.exists(p)), None)

    if not path:
        return "I couldn't find that folder on your system."

    try:
        if platform.system() == "Windows":
            subprocess.run(["explorer", path])
        elif platform.system() == "Darwin":
            subprocess.run(["open", path])
        else:
            subprocess.run(["xdg-open", path])

        return f"Opened {folder_name} folder."
    except Exception as e:
        return f"Failed to open folder: {str(e)}"
