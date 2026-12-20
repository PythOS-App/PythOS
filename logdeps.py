import logging
from pathlib import Path

# 1. Build path: <folder_containing_this_script>/logs/pythos.log
LOG_DIR = Path(__file__).resolve().parent / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)  # Creates logs/ automatically if missing
LOG_FILE = LOG_DIR / "pythos.log"

# 2. Configure logging to write to logs/pythos.log
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.WARNING,  # Default level; can be changed with changeLogLevel()
    format="%(asctime)s - %(levelname)s - %(message)s"
)

LEVEL_MAP = {
    0: logging.DEBUG,
    1: logging.INFO,
    2: logging.WARNING,
    3: logging.ERROR,
    4: logging.CRITICAL,
}

def addEntry(severity: int, source: str, message: str):
    if type(severity) is not int or not isinstance(message, str):
        logging.error(f"Invalid types. Severity: {type(severity)}, Message: {type(message)}")
        return

    log_level = LEVEL_MAP.get(severity)
    if log_level is None:
        logging.error(f"Unknown severity level: {severity}. Message: {message}")
        return

    logging.log(log_level, f"[{source}] {message}")

def changeLogLevel(level: int):
    if type(level) is not int:
        logging.error(f"Invalid type for level. Expected int, got {type(level)}")
        return

    log_level = LEVEL_MAP.get(level)
    if log_level is None:
        logging.error(f"Unknown log level: {level}")
        return

    logging.getLogger().setLevel(log_level)

def getLogLevel():
    current_level = logging.getLogger().getEffectiveLevel()
    for key, value in LEVEL_MAP.items():
        if value == current_level:
            return key
    return None
