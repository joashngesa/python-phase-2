import logging
from pathlib import Path

logger = logging.getLogger(__name__)


class FileStructureError(Exception):
    """
    Raised when the JSON payload structure does not match
    the expected format
    """

    pass


def validate_file_structure(raw_record, raw_record_path):

    record_path = Path(raw_record_path)

    logger.info("File structure validation initiated | file=%s", record_path.name)

    if not isinstance(raw_record, list):

        logger.warning(
            "File structure is expecting  a list | file=%s", record_path.name
        )
        raise FileStructureError(f"{record_path.name} must contain a top level list")

    logger.info("File structure validation completed | file=%s", record_path.name)

    return raw_record
