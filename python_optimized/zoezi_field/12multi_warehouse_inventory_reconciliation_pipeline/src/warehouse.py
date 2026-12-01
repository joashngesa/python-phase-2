def group_warehouse_tbl(transformed):

    warehouse_tbl = {}

    for record in transformed:

        modify = record.copy()

        wh_id = modify.get("warehouse_id")
        wh_city = modify.get("warehouse_city")
        reco_id = modify.get("reconciliation_id")
        reco_result = modify.get("reconciliation_result")
        financial_vr = modify.get("financial_variance")
        risk_level = modify.get("risk_level")
        grp = (wh_id, wh_city)

        if grp not in warehouse_tbl:
            warehouse_tbl[grp] = {
                "warehouse_id": wh_id,
                "warehouse_city": wh_city,
                "total_records": 0,
                "matched_count": 0,
                "shortage_count": 0,
                "surplus_count": 0,
                "total_shortage_value": 0,
                "total_surplus_value": 0,
                "net_financial_variance": 0,
                "high_risk_count": 0,
            }

        group = warehouse_tbl[grp]
        group["total_records"] += 1

        if reco_result == "Matched":
            group["matched_count"] += 1

        if reco_result == "Shortage":
            group["shortage_count"] += 1

        if reco_result == "Surplus":
            group["surplus_count"] += 1

        if financial_vr < 0:
            group["total_shortage_value"] += financial_vr

        if financial_vr > 0:
            group["total_surplus_value"] += financial_vr

        group["net_financial_variance"] += financial_vr

        if risk_level == "High":
            group["high_risk_count"] += 1

    group_tbl = list(warehouse_tbl.values())
    return group_tbl
