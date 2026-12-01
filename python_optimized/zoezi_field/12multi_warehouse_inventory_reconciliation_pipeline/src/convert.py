from decimal import Decimal, InvalidOperation
from datetime import datetime
import logging

# Convert numbers into numerics, integers & float

logger = logging.getLogger(__name__)


def convert_tbl(raw):

    logger.debug(
        "conversion initiated | record_count=%d",
        len(raw),
    )
    converted = []

    for file in raw:

        translated = file.copy()

        # convert system_quantity
        system_qt = translated.get("system_quantity")

        if system_qt is None or system_qt.strip() == "":
            translated["error_reasons"] = "system_quantity is none or missing"

        else:
            try:
                translated["system_quantity"] = int(system_qt)

            except ValueError:
                translated["error_reasons"] = "system_quantity should be integer"

        # convert physical_quantity
        physical_qt = translated.get("physical_quantity")

        if physical_qt is None or physical_qt.strip() == "":
            translated["error_reasons"] = "physical_quantity is none or missing"

        else:
            try:
                translated["physical_quantity"] = int(physical_qt)
            except ValueError:
                translated["error_reasons"] = "physical_quantity should be integer"

        # convert unit_cost
        unit_cost = translated.get("unit_cost")

        if unit_cost is None or unit_cost.strip() == "":
            translated["error_reasons"] = "unit_cost is none or missing"

        else:
            try:
                translated["unit_cost"] = Decimal(unit_cost)
            except InvalidOperation:
                translated["error_reasons"] = "unit_cost should be in currency state"

        # convert reconciliation_date
        reconciliation_date = translated.get("reconciliation_date")

        if reconciliation_date is None or reconciliation_date.strip() == "":
            translated["error_reasons"] = "reconciliation_date is none or missing"

        else:
            try:
                translated["reconciliation_date"] = datetime.strptime(
                    reconciliation_date, "%Y-%m-%d"
                ).date()
            except ValueError:
                translated["error_reasons"] = (
                    "reconciliation_date should be in date format"
                )

        converted.append(translated)

    logger.info("conversion completed")

    return converted
