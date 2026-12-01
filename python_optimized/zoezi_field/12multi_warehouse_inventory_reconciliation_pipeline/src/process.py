import json
from time import perf_counter
from pathlib import Path
import logging

from src.config import INPUT_DIR
from src.config import VALID_DIR
from src.config import VALID_COLUMNS
from src.config import OUTPUT_DELIMITER
from src.config import INVALID_DIR
from src.config import INVALID_COLUMNS
from src.config import TRANSFORMED_DIR
from src.config import PIPELINE_SUMMARY_DIR
from src.config import RECORD_SUMMARY_DIR
from src.config import TRANSFORMED_COLUMNS
from src.config import WAREHOUSE_COLUMNS
from src.config import PRODUCT_COLUMNS
from src.config import FILE_METRICS_COLUMNS

from src.read import extract_tbl
from src.metrics import build_success_file_metrics, build_failed_file_metrics
from src.convert import convert_tbl
from src.valid_invalid import validity_tbl_split
from src.transform import transform_tbl
from src.warehouse import group_warehouse_tbl
from src.product import product_category_tbl
from src.write import write_output
from src.scan import scan_input_dir
from src.cmd_argument import add_cmd_argument

logger = logging.getLogger(__name__)


def handle_file_failure(
    file_path: Path,
    status: str,
    error: Exception,
    stage: str,
    start_time: float,
):

    duration = perf_counter() - start_time
    file_result = build_failed_file_metrics(
        file_name=file_path.name,
        execution_status=status,
        error=error,
        stage=stage,
        duration=duration,
    )

    logger.exception(
        "file processing failed | file=%s | "
        "status=%s | error=%s |duration_seconds=%.3f",
        file_path.name,
        status,
        type(error).__name__,
        duration,
    )
    return file_result


def process_one_file(raw_path):
    """
    📂 This function processes each file in the pipeline
    📥 it receives raw_file_path from scan module 🔎
    📤 outputs file_result of each file to the process folder function

    """
    raw = Path(raw_path)
    start_time = perf_counter()
    stage = "initialization"

    logger.debug("file processing initiated | file=%s", raw.name)

    try:
        stage = "reading"
        data = extract_tbl(raw)

        stage = "conversion"
        converted = convert_tbl(data)

        stage = "validation"
        invalid, valid = validity_tbl_split(converted)

        stage = "transformation"
        transformed = transform_tbl(valid)

        stage = "warehouse_synopsis"
        warehouse_syn = group_warehouse_tbl(transformed)

        stage = "product_synopsis"
        product_syn = product_category_tbl(transformed)

        stage = "writing output"
        file_stem = raw.stem

        write_output(
            valid,
            VALID_DIR / f"{file_stem}_valid.csv",
            OUTPUT_DELIMITER,
            VALID_COLUMNS,
        )
        write_output(
            invalid,
            INVALID_DIR / f"{file_stem}_invalid.csv",
            OUTPUT_DELIMITER,
            INVALID_COLUMNS,
        )
        write_output(
            transformed,
            TRANSFORMED_DIR / f"{file_stem}_transformed.csv",
            OUTPUT_DELIMITER,
            TRANSFORMED_COLUMNS,
        )
        write_output(
            warehouse_syn,
            RECORD_SUMMARY_DIR / f"{file_stem}_warehouse_summary.csv",
            OUTPUT_DELIMITER,
            WAREHOUSE_COLUMNS,
        )
        write_output(
            product_syn,
            RECORD_SUMMARY_DIR / f"{file_stem}_product_summary.csv",
            OUTPUT_DELIMITER,
            PRODUCT_COLUMNS,
        )

        duration = perf_counter() - start_time
        stage = "file_metrics_construct"
        file_result = build_success_file_metrics(
            file_name=raw.name,
            raw_count=len(data),
            valid_count=len(valid),
            invalid_count=len(invalid),
            transformed_count=len(transformed),
            warehouse_syn_count=len(warehouse_syn),
            product_syn_count=len(product_syn),
            duration=duration,
        )

        stage = "write file metrics"
        write_output(
            [file_result],
            PIPELINE_SUMMARY_DIR / f"{file_stem}_file_metrics.csv",
            OUTPUT_DELIMITER,
            FILE_METRICS_COLUMNS,
        )

        logger.debug(
            "file processing completed | file=%s | "
            "raw_count=%d | valid_count=%d | invalid_count=%d | "
            "transformed_count=%d | warehouse_count=%d | "
            "product_count=%d | duration=%.3f",
            raw.name,
            file_result["raw_count"],
            file_result["valid_count"],
            file_result["invalid_count"],
            file_result["transformed_count"],
            file_result["warehouse_tbl_count"],
            file_result["product_tbl_count"],
            duration,
        )

        return file_result

    except json.JSONDecodeError as error:
        return handle_file_failure(
            file_path=raw,
            status="JSON parsing error",
            error=error,
            stage=stage,
            start_time=start_time,
        )

    except UnicodeDecodeError as error:
        return handle_file_failure(
            file_path=raw,
            status="encoding failed",
            error=error,
            stage=stage,
            start_time=start_time,
        )

    except PermissionError as error:
        return handle_file_failure(
            file_path=raw,
            status=f"permission denied during {stage}",
            error=error,
            stage=stage,
            start_time=start_time,
        )

    except ValueError as error:
        return handle_file_failure(
            file_path=raw,
            status=f"invalid value during {stage}",
            error=error,
            stage=stage,
            start_time=start_time,
        )

    except Exception as error:
        return handle_file_failure(
            file_path=raw,
            status=f"unexpected error during {stage}",
            error=error,
            stage=stage,
            start_time=start_time,
        )


def process_all_files():
    """
    🗂️ captures folders metrics: function process all files in the pipeline
    return of the function ✅file_results will be used in the execute model
    """
    batch_start_time = perf_counter()
    file_results = []
    arg = add_cmd_argument()

    try:
        stage = "file scanning"
        raw = scan_input_dir(INPUT_DIR, arg.file_pattern)
        logger.info("batch processing initiated | total_files=%d | ", len(raw))

    except PermissionError as error:
        return build_failed_file_metrics(
            file_name="N/A",
            execution_status="input directory access denied",
            error=error,
            stage=stage,
            duration=perf_counter() - batch_start_time,
        )

    except FileNotFoundError as error:
        return build_failed_file_metrics(
            file_name="N/A",
            execution_status="input directory not found",
            error=error,
            stage=stage,
            duration=perf_counter() - batch_start_time,
        )

    except NotADirectoryError as error:
        return build_failed_file_metrics(
            file_name="N/A",
            execution_status="input path has no directory",
            error=error,
            stage=stage,
            duration=perf_counter() - batch_start_time,
        )

    except ValueError as error:
        return build_failed_file_metrics(
            file_name="N/A",
            execution_status=f"no matching files from {arg.file_pattern}",
            error=error,
            stage=stage,
            duration=perf_counter() - batch_start_time,
        )

    for file in raw:

        file_result = process_one_file(file)
        file_results.append(file_result)

    batch_duration = perf_counter() - batch_start_time
    logger.info(
        "Batch process completed | total_files=%d | batch_duration=%d",
        len(raw),
        batch_duration,
    )

    return file_results
