def pipeline_digest(file_results: list[dict]) -> dict:

    total_files = len(file_results)
    success_list = [
        "completed with invalid",
        "completed with no valid",
        "complete success",
    ]
    successful_files = sum(
        1
        for table in file_results
        if table is not None and table.get("execution_status") in success_list
    )
    failed_files = total_files - successful_files

    if total_files == 0:
        status = "FAILED"

    elif total_files == successful_files:
        status = "SUCCESS"

    elif successful_files > 0:
        status = "PARTIAL SUCCESS"

    tot_raw_records = sum(raw.get("raw_count") or 0 for raw in file_results)
    tot_valid_records = sum(valids.get("valid_count") for valids in file_results)
    tot_invalid_records = sum(
        invalid.get("invalid_count") or 0 for invalid in file_results
    )
    tot_warehouse_records = sum(whs.get("warehouse_tbl_count") for whs in file_results)
    tot_products_records = sum(pdcts.get("product_tbl_count") for pdcts in file_results)

    return {
        "status": status,
        "total_files": total_files,
        "successful_files": successful_files,
        "failed_files": failed_files,
        "total_raw_records": tot_raw_records,
        "tot_valid_records": tot_valid_records,
        "total_invalid_records": tot_invalid_records,
        "total_warehouse_records": tot_warehouse_records,
        "total_products_records": tot_products_records,
    }
