import logging
import os

def setup_logging():
    """Configures logging for the application."""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler("automation.log"),
            logging.StreamHandler()
        ]
    )

class Color:
    """Simple ANSI color codes for terminal output."""
    PURPLE = '\033[95m'
    CYAN = '\033[96m'
    DARKCYAN = '\033[36m'
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'

def print_status(message, status="info"):
    """Prints a formatted status message to the console."""
    if status == "success":
        print(f"{Color.GREEN}[SUCCESS]{Color.END} {message}")
    elif status == "error":
        print(f"{Color.RED}[ERROR]{Color.END} {message}")
    elif status == "info":
        print(f"{Color.CYAN}[INFO]{Color.END} {message}")
    else:
        print(message)

def validate_path(path, is_file=False):
    """Checks if a path exists."""
    if is_file:
        return os.path.isfile(path)
    return os.path.isdir(path)
