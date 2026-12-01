from src.validate import validate_tbl
import logging

logger = logging.getLogger(__name__)


def validity_tbl_split(converted):

    logger.info("validation initiated | total_converted_records=%d", len(converted))
    valid = []
    invalid = []

    for diary in converted:

        is_valid, reasons = validate_tbl(diary)

        if not is_valid:
            record = diary.copy()
            record["error_reasons"] = " & ".join(reasons)
            invalid.append(record)

        else:
            valid.append(diary.copy())

    logger.info(
        "validation completed | valid_count=%d | invalid_count=%d",
        len(valid),
        len(invalid),
    )
    return invalid, valid
