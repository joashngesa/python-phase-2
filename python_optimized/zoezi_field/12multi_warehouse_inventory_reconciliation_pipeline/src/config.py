import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_VAR = BASE_DIR / ".env.config"

load_dotenv(ENV_VAR)


def environment_variable(VARIABLE_NAME):

    variable = os.getenv(VARIABLE_NAME)

    if variable is None or variable.strip() == "":
        raise ValueError(f"{VARIABLE_NAME} variable is not found")

    return variable


INPUT_DIR = BASE_DIR / environment_variable("INPUT_DIR")
VALID_DIR = BASE_DIR / environment_variable("VALID_DIR")
INVALID_DIR = BASE_DIR / environment_variable("INVALID_DIR")
QUARANTINE_DIR = BASE_DIR / environment_variable("QUARANTINE_DIR")
PIPELINE_SUMMARY_DIR = BASE_DIR / environment_variable("PIPELINE_SUMMARY_DIR")
TRANSFORMED_DIR = BASE_DIR / environment_variable("TRANSFORMED_DIR")
RECORD_SUMMARY_DIR = BASE_DIR / environment_variable("RECORD_SUMMARY_DIR")

LOG_FOLDER = BASE_DIR / "logs"
LOG_FILE = LOG_FOLDER / "warehouse_inventory_pipeline.log"

PIPELINE_NAME = "multi_warehouse_inventory_reconciliation_pipeline"

REQUIRED_FIELDS = [
    "reconciliation_id",
    "warehouse_id",
    "warehouse_city",
    "sku",
    "product_category",
    "system_quantity",
    "physical_quantity",
    "unit_cost",
    "reconciliation_date",
    "counted_by",
    "reconciliation_status",
]

NORMAL_RECONCILIATION_STATUS = [
    "APPROVED",
    "REVIEWED",
    "SUBMITTED",
]
STRICT_RECONCILIATION_STATUS = [
    "APPROVED",
    "REVIEWED",
]

VALID_COLUMNS = [
    "reconciliation_id",
    "warehouse_id",
    "warehouse_city",
    "sku",
    "product_category",
    "system_quantity",
    "physical_quantity",
    "unit_cost",
    "reconciliation_date",
    "counted_by",
    "reconciliation_status",
]

INVALID_COLUMNS = [
    "reconciliation_id",
    "warehouse_id",
    "warehouse_city",
    "sku",
    "product_category",
    "system_quantity",
    "physical_quantity",
    "unit_cost",
    "reconciliation_date",
    "counted_by",
    "reconciliation_status",
    "error_reasons",
]

TRANSFORMED_COLUMNS = [
    "reconciliation_id",
    "warehouse_id",
    "warehouse_city",
    "sku",
    "product_category",
    "system_quantity",
    "physical_quantity",
    "unit_cost",
    "reconciliation_date",
    "counted_by",
    "reconciliation_status",
    "quality_variance",
    "financial_variance",
    "variance_percentage",
    "reconciliation_result",
    "risk _level",
]

WAREHOUSE_COLUMNS = [
    "warehouse_id",
    "warehouse_city",
    "total_records",
    "matched_count",
    "shortage_count",
    "surplus_count",
    "total_shortage_value",
    "total_surplus_value",
    "net_financial_variance",
    "high_risk_count",
]

PRODUCT_COLUMNS = [
    "product_category",
    "total_valid_records",
    "total_matched_records",
    "total_shortage_records",
    "total_surplus_records",
    "net_financial_variance",
    "high_risk_records",
]

OUTPUT_DELIMITER = "|"

FILE_METRICS_COLUMNS = [
    "file_name",
    "execution_status",
    "raw_count",
    "valid_count",
    "invalid_count",
    "transformed_count",
    "warehouse_tbl_count",
    "product_tbl_count",
    "duration",
]

PIPELINE_METRICS_COLUMN = [
    "status",
    "total_files",
    "successful_files",
    "failed_files",
    "total_raw_records",
    "tot_valid_records",
    "total_invalid_records",
    "total_warehouse_records",
    "total_products_records",
]
