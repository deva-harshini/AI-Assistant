# Put helpers here if you want to extend project (e.g., opening apps, reading files)

import os
import platform
import subprocess

def open_app(path_or_name):
    system = platform.system().lower()
    try:
        if system == "windows":
            os.startfile(path_or_name)
        elif system == "darwin":  # macOS
            subprocess.Popen(["open", path_or_name])
        else:
            subprocess.Popen([path_or_name])
        return True, None
    except Exception as e:
        return False, str(e)
