def build_success_file_metrics(
    file_name: str,
    raw_count: int,
    valid_count: int,
    invalid_count: int,
    transformed_count: int,
    warehouse_syn_count: int,
    product_syn_count: int,
    duration: float,
) -> dict:
    """
    ⏳ Summarize the sucessfully processed files in the pipeline ✅
    """

    if raw_count > 0 and invalid_count > 0:
        file_status = "completed with invalid"

    elif raw_count > 0 and valid_count == 0:
        file_status = "completed with no valid"

    elif raw_count == valid_count:
        file_status = "complete success"

    elif raw_count == 0:
        file_status = "file processing failed"

    return {
        "file_name": file_name,
        "execution_status": file_status,
        "raw_count": raw_count,
        "valid_count": valid_count,
        "invalid_count": invalid_count,
        "transformed_count": transformed_count,
        "warehouse_tbl_count": warehouse_syn_count,
        "product_tbl_count": product_syn_count,
        "duration": duration,
    }


def build_failed_file_metrics(
    file_name: str,
    execution_status: str,
    error: Exception,
    stage: str,
    duration: float,
):
    """
    🚩 This function summarizes all the files that failed the pipeline process ❌
    """

    return {
        "file_name": file_name,
        "execution_status": execution_status,
        "raw_count": 0,
        "valid_count": 0,
        "invalid_count": 0,
        "transformed_count": 0,
        "warehouse_tbl_count": 0,
        "product_tbl_count": 0,
        "failed_stage": stage,
        "error_type": type(error).__name__,
        "error_message": str(error),
        "duration": duration,
    }
