"""Optional desktop shortcuts used by the voice assistant."""
import platform
import shutil
import subprocess
import webbrowser


def _launch_first_available(candidates):
    for candidate in candidates:
        executable = shutil.which(candidate)
        if executable:
            subprocess.Popen([executable])
            return
    raise RuntimeError(f"Could not find an installed application: {', '.join(candidates)}")


def open_chrome():
    """Open Chrome when installed, otherwise open the default browser."""
    chrome_names = ["chrome", "google-chrome", "google-chrome-stable"]
    try:
        _launch_first_available(chrome_names)
    except RuntimeError:
        webbrowser.open("https://www.google.com")


def open_notepad():
    """Open the default basic text editor for the current operating system."""
    if platform.system() == "Windows":
        _launch_first_available(["notepad"])
    elif platform.system() == "Darwin":
        subprocess.Popen(["open", "-a", "TextEdit"])
    else:
        _launch_first_available(["gedit", "mousepad", "xed", "nano"])


def open_calculator():
    """Open a calculator application when one is installed."""
    if platform.system() == "Windows":
        _launch_first_available(["calc"])
    elif platform.system() == "Darwin":
        subprocess.Popen(["open", "-a", "Calculator"])
    else:
        _launch_first_available(["gnome-calculator", "kcalc", "xcalc"])


def open_youtube():
    """Open YouTube in the default browser."""
    webbrowser.open("https://www.youtube.com")
