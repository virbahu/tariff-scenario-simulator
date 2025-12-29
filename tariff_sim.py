import numpy as np

def altman_z_score(working_cap, total_assets, retained_earnings, ebit, mkt_cap, total_liabilities, revenue):
    """Altman Z-Score for supplier financial risk assessment."""
    x1 = working_cap / max(total_assets, 1)
    x2 = retained_earnings / max(total_assets, 1)
    x3 = ebit / max(total_assets, 1)
    x4 = mkt_cap / max(total_liabilities, 1)
    x5 = revenue / max(total_assets, 1)
    z = 1.2*x1 + 1.4*x2 + 3.3*x3 + 0.6*x4 + 1.0*x5
    zone = "safe" if z > 2.99 else "grey" if z > 1.81 else "distress"
    return {"z_score": round(z, 2), "zone": zone, "components": {"x1": round(x1, 3), "x2": round(x2, 3), "x3": round(x3, 3), "x4": round(x4, 3), "x5": round(x5, 3)}}

def cash_cycle(dio, dso, dpo):
    """Cash-to-cash cycle time calculation."""
    c2c = dio + dso - dpo
    return {"dio": dio, "dso": dso, "dpo": dpo, "cash_cycle_days": c2c,
            "assessment": "excellent" if c2c < 30 else "good" if c2c < 50 else "needs_improvement"}

def tariff_impact(products):
    """Calculate tariff impact across product portfolio."""
    results = []
    for p in products:
        current = p["unit_cost"] * (1 + p["current_tariff"])
        new = p["unit_cost"] * (1 + p["new_tariff"])
        impact = (new - current) * p["annual_volume"]
        results.append({"product": p["name"], "increase_per_unit": round(new - current, 2), "annual_impact": round(impact, 0), "pct_increase": round((new/current - 1)*100, 1)})
    return results

if __name__ == "__main__":
    z = altman_z_score(500000, 2000000, 800000, 300000, 1500000, 1200000, 3000000)
    print(f"Z-Score: {z['z_score']} ({z['zone']})")

    cc = cash_cycle(45, 38, 52)
    print(f"Cash Cycle: {cc['cash_cycle_days']} days ({cc['assessment']})")

    products = [{"name": "Widget-A", "unit_cost": 10, "current_tariff": 0.25, "new_tariff": 0.60, "annual_volume": 50000}]
    for r in tariff_impact(products): print(f"Tariff impact: ${r['annual_impact']:,.0f}")
