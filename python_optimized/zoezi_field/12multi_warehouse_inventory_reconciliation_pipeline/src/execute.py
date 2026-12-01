import logging
import sys

from src.config import INPUT_DIR
from src.config import PIPELINE_NAME
from src.config import PIPELINE_METRICS_COLUMN
from src.config import PIPELINE_SUMMARY_DIR
from src.config import OUTPUT_DELIMITER
from src.config import LOG_FILE

from src.process import process_all_files
from src.summary import pipeline_digest
from src.write import write_output
from src.log_config import configure_pipeline_logs

logger = logging.getLogger(__name__)


def execute_multi_warehouse_inventory_pipeline():

    logger.debug(
        "pipeline processing initiated | pipeline=%s",
        PIPELINE_NAME,
    )

    file_results = process_all_files()
    pipeline_synopsis = pipeline_digest(file_results)

    write_output(
        [pipeline_synopsis],
        PIPELINE_SUMMARY_DIR / "pipeline_digest.csv",
        OUTPUT_DELIMITER,
        PIPELINE_METRICS_COLUMN,
    )

    return pipeline_synopsis


if __name__ == "__main__":

    log_config = configure_pipeline_logs(LOG_FILE)

    try:
        pipeline_run = execute_multi_warehouse_inventory_pipeline()
        logger.debug(
            "pipeline processing completed | pipeline=%s | status=%s",
            PIPELINE_NAME,
            pipeline_run.get("status", "unknown"),
        )

    except Exception:
        logger.exception("unhandled pipeline failure | pipeline=%s", PIPELINE_NAME)

        sys.exit(1)
