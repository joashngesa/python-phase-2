import logging
from pathlib import Path
from logging.handlers import RotatingFileHandler


def configure_pipeline_logs(
    logfile_path: Path,
    console_level: int = logging.INFO,
    file_level: int = logging.DEBUG,
):
    """
    🚦 Logging configuration for the pipeline
    """

    logpath = Path(logfile_path)
    logpath.parent.mkdir(parents=True, exist_ok=True)
    formatter = logging.Formatter(
        fmt=("%(asctime)s | %(levelname)s | %(name)s | %(message)s"),
        datefmt=("%Y-%m-%d %H:%M:S"),
    )
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    console_handler.setLevel(console_level)

    file_handler = RotatingFileHandler(
        filename=logpath,
        maxBytes=5_000_000,
        backupCount=5,
        encoding="utf-8",
    )
    file_handler.setFormatter(formatter)
    file_handler.setLevel(file_level)

    root_logger = logging.getLogger()
    root_logger.setLevel(logging.DEBUG)

    # removes duplicate handlers when the module is imported
    for handler in root_logger.handlers[:]:

        handler.close()
        root_logger.removeHandler()

    root_logger.addHandler(console_handler)
    root_logger.addHandler(file_handler)
