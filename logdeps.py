import logging

logging.basicConfig(
    filename="pythos.log",
    level=logging.DEBUG,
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
