import logging
import os

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "execution.log")

os.makedirs(LOG_DIR, exist_ok=True)

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

def get_logger():
    return logging.getLogger("SahtyLogger")
