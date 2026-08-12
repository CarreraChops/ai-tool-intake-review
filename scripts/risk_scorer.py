"""
risk_scorer.py

Reads scored AI tool intakes and applies the weighted formula from
templates/scoring_rubric.md to produce a composite risk score, a risk
tier, and a default decision path for each tool. This is the
"scoring" step of the intake -> review -> decision workflow, turned
into something repeatable instead of a one-off judgment call.

Usage:
    python3 risk_scorer.py

Reads:  ../register/intake_scores.csv
Writes: ../register/reviewed_tools_register.csv
"""

import csv

INPUT_PATH = "../register/intake_scores.csv"
OUTPUT_PATH = "../register/reviewed_tools_register.csv"

WEIGHTS = {
    "data_sensitivity": 0.30,
    "vendor_maturity": 0.25,   # inverted: higher maturity = lower risk
    "transparency": 0.15,      # inverted: higher transparency = lower risk
    "business_criticality": 0.15,
    "regulatory_exposure": 0.15,
}

TIERS = [
    (2.00, "Low", "Approve. Standard periodic review (annual)."),
    (3.00, "Medium", "Approve with conditions (DLP + monitoring). Re-review in 6 months."),
    (4.00, "High", "Escalate to Security + Legal review before approval."),
    (5.01, "Critical", "Default reject. Requires CISO/Compliance sign-off to proceed."),
]


def compute_score(row):
    data_sensitivity = float(row["data_sensitivity"])
    vendor_maturity = float(row["vendor_maturity"])
    transparency = float(row["transparency"])
    business_criticality = float(row["business_criticality"])
    regulatory_exposure = float(row["regulatory_exposure"])

    score = (
        WEIGHTS["data_sensitivity"] * data_sensitivity
        + WEIGHTS["vendor_maturity"] * (6 - vendor_maturity)
        + WEIGHTS["transparency"] * (6 - transparency)
        + WEIGHTS["business_criticality"] * business_criticality
        + WEIGHTS["regulatory_exposure"] * regulatory_exposure
    )
    return round(score, 2)


def tier_for_score(score):
    for threshold, tier, decision in TIERS:
        if score <= threshold:
            return tier, decision
    return "Critical", TIERS[-1][2]


def main():
    with open(INPUT_PATH, newline="") as f:
        rows = list(csv.DictReader(f))

    results = []
    for row in rows:
        score = compute_score(row)
        tier, decision = tier_for_score(score)
        results.append({
            "tool_name": row["tool_name"],
            "requested_by": row["requested_by"],
            "risk_score": score,
            "risk_tier": tier,
            "recommended_decision": decision,
        })

    fieldnames = ["tool_name", "requested_by", "risk_score", "risk_tier", "recommended_decision"]
    with open(OUTPUT_PATH, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    print(f"Scored {len(results)} tools.\n")
    print(f"{'Tool':30s} {'Score':>6s}  {'Tier':10s} Recommended path")
    print("-" * 90)
    for r in results:
        print(f"{r['tool_name']:30s} {r['risk_score']:>6.2f}  {r['risk_tier']:10s} {r['recommended_decision']}")
    print(f"\nFull register written to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
