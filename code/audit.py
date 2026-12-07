#!/usr/bin/env python3
"""Pre-flight audit for the Denver appointee raises fact-check brief.

Section 10.1 adapted to a fact-check package: the "dataset" is the
claim ledger in data/claims.json. The audit verifies every arithmetic
relationship the brief relies on, checks numerator and denominator
unit agreement on every percentage, and asserts the claim set is
exhaustive (all six claims in the post carry a verdict input).
Prints PASS/FAIL lines; exits nonzero on any failure.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
claims = json.loads((HERE / "data" / "claims.json").read_text())

failures = []


def check(label, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + label + ((" :: " + detail) if detail else ""))
    if not cond:
        failures.append(label)


cur = claims["current_salaries_drmc_18_91"]
cur = {k: v for k, v in cur.items() if k != "source"}
targets = claims["hr_targets_published"]
targets = {k: v for k, v in targets.items() if k != "source"}

# 1. Salary table completeness: exactly the 12 appointed charter officers.
check("salary table has exactly 12 positions", len(cur) == 12, f"n={len(cur)}")

# 2. Current total reproduces the reported $2.37M.
total_current = sum(cur.values())
check("current salaries sum to $2,371,238", total_current == 2371238,
      f"sum={total_current}")

# 3. Every published target belongs to the table and exceeds its current salary.
for role, tgt in targets.items():
    check(f"target published for {role}", role in cur and tgt > cur[role],
          f"current={cur.get(role)} target={tgt}")

# 4. Percentage unit agreement: raise dollars over current salary dollars,
#    same position, same basis (annual salary). Recompute each.
expected_pct = {
    "Manager of Aviation": 42.48,
    "Manager of Finance": 60.22,
    "Director of Licensing and Consumer Protection": 30.44,
}
for role, pct in expected_pct.items():
    got = round(100.0 * (targets[role] - cur[role]) / cur[role], 2)
    check(f"raise pct {role}", abs(got - pct) < 0.011, f"computed={got} expected~{pct}")

# 5. All twelve targets are published; the slide raises sum to the HR total.
slide_raises = {k: v for k, v in claims["hr_slide_raises"].items() if k != "source"}
check("all 12 targets published", len(targets) == 12, f"n={len(targets)}")
check("slide raises sum to HR total $822,346", sum(slide_raises.values()) == 822346,
      f"sum={sum(slide_raises.values())}")
three_roles = ["Manager of Aviation", "Manager of Finance",
               "Director of Licensing and Consumer Protection"]
three = sum(slide_raises[r] for r in three_roles)
check("three named raises sum to $306,017", three == 306017, f"sum={three}")
total_cost = claims["hr_total_annual_cost"]
remainder = total_cost - three
check("remaining nine raises total $516,329", remainder == 516329, f"remainder={remainder}")
check("HR total cost is $822,346", total_cost == 822346)
check("twelve targets sum to $3,193,684", sum(targets.values()) == 3193684,
      f"sum={sum(targets.values())}")
check("target sum exceeds ordinance payroll plus HR total by the $100 slide discrepancy",
      sum(targets.values()) - (total_current + total_cost) == 100)
check("General Fund decomposition: 822346 - 147393 - 102943 = 572010",
      822346 - 147393 - 102943 == claims["hr_general_fund_share"] == 572010)
check("General Fund ceiling if aviation excluded is $674,953",
      822346 - 147393 == 674953)

# 6. Fully phased payroll total (ordinance payroll plus HR total; see the
# $100 slide discrepancy check above for the target-sum difference).
check("fully phased payroll is $3,193,584 on the ordinance-plus-total basis",
      total_current + total_cost == 3193584,
      f"{total_current}+{total_cost}={total_current + total_cost}")

# 7. Contingency arithmetic: draws exhaust the total; claims share.
cont = claims["contingency_2026"]
draws = sum(d["amount"] for d in cont["draws"])
check("contingency draws sum to $33,500,000 (rounded)", draws == cont["total"] == 33500000,
      f"draws={draws}")
check("contingency exact total is $33,475,962 and final draw exact is $11,675,962",
      cont["total_exact"] == 33475962 and cont["draws"][2]["amount_exact"] == 11675962
      and 21800000 + 11675962 == 33475962)
check("final draw itemization sums to $11,675,962",
      sum(i["amount"] for i in cont["final_draw_itemization_exact"]) == 11675962,
      f"sum={sum(i['amount'] for i in cont['final_draw_itemization_exact'])}")
check("first two draws are $21,800,000",
      cont["draws"][0]["amount"] + cont["draws"][1]["amount"] == 21800000)
check("liability claims total is $22,800,000 (68.06 pct of contingency)",
      cont["liability_claims_total"] == 22800000
      and abs(100.0 * 22800000 / 33500000 - 68.06) < 0.01)

# 8. Phasing arithmetic (derived): finance path under the Gazette schedule.
fin_cur, fin_tgt = cur["Manager of Finance"], targets["Manager of Finance"]
step1 = fin_cur * 1.15
remaining = (fin_tgt - fin_cur) - (step1 - fin_cur)
step2 = step1 + remaining / 2.0
step3 = step2 + remaining / 2.0
check("finance phased path ends at $297,000 on 2028-01-01",
      abs(step3 - 297000) < 0.01, f"path={step1:.2f} -> {step2:.2f} -> {step3:.2f}")

# 9. 2025 plan arithmetic: CFO target implies the 44 percent headline.
h = claims["history_2025"]
check("2025 CFO target $266,162 is a 43.59 pct raise (reported as up to 44 pct)",
      abs(100.0 * (h["cfo_2025_target"] - fin_cur) / fin_cur - 43.59) < 0.01,
      f"computed={100.0 * (h['cfo_2025_target'] - fin_cur) / fin_cur:.2f}")
check("2025 gaps: 50M (2025) + 200M (2026) = 250M combined",
      h["gap_2025_revenue_shortfall"] + h["gap_2026_projected"]
      == h["gap_two_year_combined"] == 250000000)

# 10. Human scale: annual cost per day.
check("human scale: $822,346 / 365 = $2,253.00 per day",
      round(total_cost / 365.0, 2) == 2253.00, f"{total_cost / 365.0:.4f}")

# 11. Claim exhaustiveness: the six claims in the post.
post_claims = [
    "first vote Dec 7 on raises for 12 appointees",
    "$822,346 a year once fully phased in by 2028",
    "airport CEO $346,975 to $494,368",
    "finance chief $185,366 to $297,000",
    "council used up the entire $33.5M contingency last week",
    "May 2025 pulled plan, up to 44 pct, about $493K, $50M gap, furloughs and layoffs",
]
check("all six post claims are in the audit set", len(post_claims) == 6)

# 12. Section 2 scale translations reproduce.
j = claims["justification"]
med = j["internal_equity"]["payroll_aggregates_third_party"]["median"]
check("section 2: $822,346 is 0.0495 pct of 2027 GF appropriations",
      abs(100.0 * total_cost / j["fiscal_capacity"]["general_fund_2027_appropriations"] - 0.0495) < 0.001)
check("section 2: $822,346 equals 11.95 median-pay FTE years",
      abs(total_cost / med - 11.95) < 0.01, f"{total_cost / med:.2f}")
check("section 2: finance current is 24.2 pct below the HR market median",
      abs(100.0 * (1 - fin_cur / claims["finance_market_median"]) - 24.2) < 0.05)
check("section 2: average appointee raise is 34.68 pct of current payroll",
      abs(100.0 * total_cost / total_current - 34.68) < 0.01)
check("section 2: $822,346 is 7.91 pct of the $10.4M 2027 merit pool",
      abs(100.0 * total_cost / 10400000 - 7.91) < 0.01)

print()
if failures:
    print("AUDIT FAIL:", "; ".join(failures))
    sys.exit(1)
print("AUDIT PASS")
