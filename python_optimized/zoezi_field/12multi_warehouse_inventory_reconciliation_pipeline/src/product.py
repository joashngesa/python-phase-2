def product_category_tbl(transformed):

    pdt_synopsis = {}

    for record in transformed:

        altered = record.copy()

        reco_id = altered.get("reconciliation_id")
        reco_result = altered.get("reconciliation_result")
        financial_vr = altered.get("financial_variance")
        product_category = altered.get("product_category")
        risk_level = altered.get("risk_level")

        if product_category not in pdt_synopsis:
            pdt_synopsis[product_category] = {
                "product_category": product_category,
                "total_valid_records": 0,
                "total_matched_records": 0,
                "total_shortage_records": 0,
                "total_surplus_records": 0,
                "net_financial_variance": 0,
                "high_risk_records": 0,
            }

        group = pdt_synopsis[product_category]

        group["total_valid_records"] += 1

        if reco_result == "Matched":
            group["total_matched_records"] += 1

        if reco_result == "Shortage":
            group["total_shortage_records"] += 1

        if reco_result == "Surplus":
            group["total_surplus_records"] += 1

        group["net_financial_variance"] += financial_vr

        if risk_level == "High":
            group["high_risk_records"] += 1

    product_syn_tbl = list(pdt_synopsis.values())

    return product_syn_tbl
