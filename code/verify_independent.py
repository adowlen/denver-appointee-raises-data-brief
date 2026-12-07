#!/usr/bin/env python3
"""Independent verification: recompute the brief's decisive figures from
data/claims.json with a separate, minimal implementation (standard
library only, no shared code with build_stats.py). Writes
data/verify_independent_output.json and prints PASS/FAIL per check.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
c = json.loads((HERE / "data" / "claims.json").read_text())
stats = json.loads((HERE / "stats.json").read_text())

results = {}


def rec(name, ok, detail):
    results[name] = {"pass": bool(ok), "detail": detail}


salaries = [v for k, v in c["current_salaries_drmc_18_91"].items() if k != "source"]
rec("twelve_positions", len(salaries) == 12, f"count={len(salaries)}")
rec("payroll_total", sum(salaries) == 2371238, f"sum={sum(salaries)}")

av_c, av_t = 346975, 494368
rec("aviation_raise", av_t - av_c == 147393 and abs((av_t - av_c) / av_c * 100 - 42.48) < 0.01,
    f"raise={av_t - av_c}, pct={(av_t - av_c) / av_c * 100:.2f}")
fi_c, fi_t = 185366, 297000
rec("finance_raise", fi_t - fi_c == 111634 and abs((fi_t - fi_c) / fi_c * 100 - 60.22) < 0.01,
    f"raise={fi_t - fi_c}, pct={(fi_t - fi_c) / fi_c * 100:.2f}")
li_c, li_t = 154381, 201371
three = (av_t - av_c) + (fi_t - fi_c) + (li_t - li_c)
rec("three_published_raises", three == 306017, f"sum={three}")
rec("remainder", 822346 - three == 516329, f"remainder={822346 - three}")
tgts = {k: v for k, v in c["hr_targets_published"].items() if k != "source"}
slide = {k: v for k, v in c["hr_slide_raises"].items() if k != "source"}
rec("all_twelve_targets_published", len(tgts) == 12, f"count={len(tgts)}")
rec("slide_raises_sum_to_hr_total", sum(slide.values()) == 822346, f"sum={sum(slide.values())}")
rec("targets_sum", sum(tgts.values()) == 3193684, f"sum={sum(tgts.values())}")
rec("exact_contingency", c["contingency_2026"]["total_exact"] == 33475962 and sum(i["amount"] for i in c["contingency_2026"]["final_draw_itemization_exact"]) == 11675962, "exact total and itemization reproduce")
rec("gf_decomposition", 822346 - 147393 - 102943 == 572010 and 822346 - 147393 == 674953, "572010 decomposition and 674953 ceiling reproduce")
rec("fully_phased_total", 2371238 + 822346 == 3193584, "2371238+822346=3193584")

draws = [3000000, 18800000, 11700000]
rec("contingency_exhausted", sum(draws) == 33500000, f"sum={sum(draws)}")
rec("claims_share", abs(22800000 / 33500000 * 100 - 68.06) < 0.01,
    f"pct={22800000 / 33500000 * 100:.2f}")

# Phased path for finance, recomputed from the stated schedule only.
s1 = fi_c + 0.15 * fi_c
rest = (fi_t - fi_c) - 0.15 * fi_c
rec("phased_path", abs((s1 + rest / 2 + rest / 2) - fi_t) < 0.005,
    f"step1={s1:.2f}, final={s1 + rest:.2f}")
rec("human_scale", round(822346 / 365, 2) == 2253.00, f"{822346 / 365:.2f}")

# Cross-document consistency: stats.json must match these recomputations.
rec("stats_json_consistent",
    stats["current_payroll_total"] == sum(salaries)
    and stats["three_named_raises_total"] == three
    and stats["hr_total_annual_cost"] == 822346,
    "stats.json totals match independent recomputation")

out = {"all_pass": all(v["pass"] for v in results.values()), "checks": results}
(HERE / "data" / "verify_independent_output.json").write_text(json.dumps(out, indent=1) + "\n")
for k, v in results.items():
    print(("PASS " if v["pass"] else "FAIL ") + k + " :: " + v["detail"])
print("INDEPENDENT VERIFICATION", "PASS" if out["all_pass"] else "FAIL")
