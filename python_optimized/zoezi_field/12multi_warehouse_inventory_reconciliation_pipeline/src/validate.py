from src.config import REQUIRED_FIELDS
from decimal import Decimal
from datetime import date


def validate_tbl(diary):

    reason = []

    for column in REQUIRED_FIELDS:
        if column not in diary:
            reason.append(f"{column} is missing")

    # reconciliation_id validation
    reconciliation_id = diary.get("reconciliation_id")

    if reconciliation_id is None:
        reason.append("reconciliation_id is missing")

    elif not isinstance(reconciliation_id, str):
        reason.append("reconciliation_id should be string")

    elif reconciliation_id.strip() == "":
        reason.append("reconciliation_id is blank")

    # warehouse_id validation
    warehouse_id = diary.get("warehouse_id")

    if warehouse_id is None:
        reason.append("warehouse_id is missing")

    elif not isinstance(warehouse_id, str):
        reason.append("warehouse_id should be string")

    elif warehouse_id.strip() == "":
        reason.append("warehouse_id is blank")

    # warehouse_city validation
    warehouse_city = diary.get("warehouse_city")

    if warehouse_city is None:
        reason.append("warehouse_city is missing")

    elif not isinstance(warehouse_city, str):
        reason.append("warehouse_city should be string")

    elif warehouse_city.strip() == "":
        reason.append("warehouse_city is blank")

    # sku validation
    sku = diary.get("sku")

    if sku is None:
        reason.append("sku is missing")

    elif not isinstance(sku, str):
        reason.append("sku should be string")

    elif sku.strip() == "":
        reason.append("sku is is blank")

    # product_category validation
    product_category = diary.get("product_category")

    if product_category is None:
        reason.append("product_category is missing")

    elif not isinstance(product_category, str):
        reason.append("product_category should be string")

    elif product_category.strip() == "":
        reason.append("product_category is blank")

    # system_quantity validation
    system_quantity = diary.get("system_quantity")

    if system_quantity in (None, ""):
        reason.append("system_quantity is missing or blank")

    elif not isinstance(system_quantity, int):
        reason.append("system_quantity should be a number")

    elif system_quantity < 0:
        reason.append("system quantity is a non negative integer")

    # physical_quantity validation
    physical_quantity = diary.get("physical_quantity")

    if physical_quantity in (None, ""):
        reason.append("physical_quantity is missing or blank")

    elif not isinstance(physical_quantity, int):
        reason.append("physical_quantity should be a number")

    elif physical_quantity < 0:
        reason.append("physical_quantity should be a non_negative integer")

    # unit_cost validation
    unit_cost = diary.get("unit_cost")

    if unit_cost in (None, ""):
        reason.append("unit_cost is missing or blank")

    elif not isinstance(unit_cost, Decimal):
        reason.append("unit_cost should be in decimal format")

    elif not unit_cost.is_finite():
        # not Nan or infinity
        reason.append("unit_cost must be a finite number")

    elif unit_cost < 0:
        reason.append("unit_cost should be non negative number")

    # reconciliation_date validation
    reconciliation_date = diary.get("reconciliation_date")

    if reconciliation_date in (None, ""):
        reason.append("reconciliation_date is missing or blank")

    elif not isinstance(reconciliation_date, date):
        reason.append("reconciliation_date should be iso valid date")

    # counted by validation
    counted_by = diary.get("counted_by")

    if counted_by is None:
        reason.append("counted_by is missing")

    elif not isinstance(counted_by, str):
        reason.append("counted_by should be string")

    elif counted_by.strip() == "":
        reason.append("counted_by is blank")

    # reconciliation_status validation
    reconciliation_status = diary.get("reconciliation_status")

    if reconciliation_status is None:
        reason.append("reconciliation_status is missing")

    elif not isinstance(reconciliation_status, str):
        reason.append("reconciliation_status should be string")

    elif reconciliation_status.strip() == "":
        reason.append("reconciliation_status is blank")

    # return summary
    if reason:
        return None, reason

    else:
        return True, reason
