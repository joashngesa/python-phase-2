from pathlib import Path
import logging

logger = logging.getLogger(__name__)


def scan_input_dir(input_path, folder_pattern):

    folder_path = Path(input_path)

    if not folder_path.exists():
        logger.debug("Input folder not found | path=%s", folder_path)
        raise FileNotFoundError(f"{folder_path} is not found")

    if not folder_path.is_dir():
        logger.error("Input path has no directory | path=%s", folder_path)
        raise NotADirectoryError(f"{folder_path} is not a folder")

    records = sorted(
        file for file in folder_path.glob(folder_pattern) if file.is_file()
    )

    if not records:
        logger.error(
            "Input scan completed with no matching files | file_pattern=%s | path=%s",
            folder_pattern,
            folder_path,
        )
        raise ValueError(f"no file matching {folder_pattern}")

    logger.debug(
        "Input scan completed | files_detected=%d | files=%s",
        len(records),
        [table for table in records],
    )
    return records
