import logging

logger = logging.getLogger(__name__)


def quality_variance(record):

    physical_quantity = record.get("physical_quantity")
    system_quantity = record.get("system_quantity")

    return physical_quantity - system_quantity


def financial_variance(record, qt_variance):

    unit_cost = record.get("unit_cost")

    return qt_variance * unit_cost


def variance_pctg(record, qt_variance):

    system_quantity = record.get("system_quantity")

    if system_quantity == 0:
        var_pct = 0

    else:
        var_pct = (qt_variance / system_quantity) * 100

    return var_pct


def reconciliation_classification(qt_variance):

    if qt_variance == 0:
        return "Matched"

    elif qt_variance < 0:
        return "Shortage"

    elif qt_variance > 0:
        return "Surplus"


def risk_classification(financial_variance):
    if financial_variance > 500:
        return "High"

    elif financial_variance > 100:
        return "Medium"

    else:
        return "Low"


def transform_tbl(valid):

    logger.info("transformation initiated | ")
    transformed = []

    for record in valid:
        revamped = record.copy()

        qt_variance = quality_variance(record)
        financial_var = financial_variance(record, qt_variance)
        revamped["quality_variance"] = qt_variance
        revamped["financial_variance"] = financial_var
        revamped["variance_percentage"] = variance_pctg(record, qt_variance)
        revamped["reconciliation_result"] = reconciliation_classification(qt_variance)
        revamped["risk_level"] = risk_classification(financial_var)

        transformed.append(revamped)

    logger.info("Transformation completed | transformed_count=%d", len(transformed))
    return transformed
