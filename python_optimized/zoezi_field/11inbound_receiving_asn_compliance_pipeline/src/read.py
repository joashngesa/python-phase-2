import json
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


class EmptyFileError(Exception):
    """
    Raised when the file from source is empty
    """

    pass


def read_json_file(file_path):

    raw_path = Path(file_path)
    logger.info("Read file initiated | file=%s", raw_path.name)

    if raw_path.stat().st_size == 0:
        logger.warning("File empty | file=%s", raw_path.name)
        raise EmptyFileError(f"{file_path} is empty")

    with raw_path.open("r", encoding="utf-8") as file:
        raw_file = json.load(file)

    logger.info("File read completed | file=%s", raw_path.name)

    return raw_file
