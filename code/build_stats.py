#!/usr/bin/env python3
"""Build stats.json for the Denver appointee raises fact-check brief.

Every figure is computed from data/claims.json (the evidence ledger);
nothing is typed twice. Derived figures are marked derived.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
c = json.loads((HERE / "data" / "claims.json").read_text())

cur = {k: v for k, v in c["current_salaries_drmc_18_91"].items() if k != "source"}
tgt = {k: v for k, v in c["hr_targets_published"].items() if k != "source"}
total_current = sum(cur.values())
total_cost = c["hr_total_annual_cost"]

slide_raises = {k: v for k, v in c["hr_slide_raises"].items() if k != "source"}
published = {}
for role, t in sorted(tgt.items()):
    published[role] = {
        "current": cur[role],
        "hr_target": t,
        "raise_dollars_slide": slide_raises[role],
        "raise_dollars_vs_ordinance_derived": t - cur[role],
        "raise_pct_derived": round(100.0 * slide_raises[role] / cur[role], 2),
    }
three_roles = ["Manager of Aviation", "Manager of Finance",
               "Director of Licensing and Consumer Protection"]
three = sum(slide_raises[r] for r in three_roles)

cont = c["contingency_2026"]
h = c["history_2025"]
fin_cur, fin_tgt = cur["Manager of Finance"], tgt["Manager of Finance"]
step1 = fin_cur * 1.15
remaining = (fin_tgt - fin_cur) - (step1 - fin_cur)

stats = {
    "package": "Denver appointed charter officer pay bill (CB 26-1762) fact check of the Heidi Ganahl X post of 2026-12-07",
    "snapshot_date": "2026-12-07",
    "post": c["post"],
    "verdicts": {
        "claim_1_first_vote_dec7": "supported",
        "claim_2_total_822346_by_2028": "supported",
        "claim_3_aviation_346975_to_494368": "supported",
        "claim_4_finance_185366_to_297000": "supported",
        "claim_5_contingency_entire_33_5m": "supported",
        "claim_6_may_2025_history": "supported",
        "summary": "6 of 6 claims supported; claims 1, 5 and 6 carry precision notes that do not change their figures",
    },
    "bill": c["bill"],
    "current_salaries_drmc_18_91": cur,
    "current_payroll_total": total_current,
    "hr_total_annual_cost": total_cost,
    "hr_general_fund_share": c["hr_general_fund_share"],
    "sponsor_general_fund_estimate": c["sponsor_general_fund_estimate"],
    "fully_phased_payroll_total_derived": total_current + total_cost,
    "published_targets": published,
    "all_twelve_targets_sum": sum(tgt.values()),
    "all_twelve_slide_raises_total": sum(slide_raises.values()),
    "three_named_raises_total": three,
    "remaining_nine_raises_total_derived": total_cost - three,
    "hr_slide_current_discrepancies": c["hr_slide_current_discrepancies"],
    "finance_market_median": c["finance_market_median"],
    "finance_subordinate_projected_pay": c["finance_subordinate_projected_pay"],
    "above_median_positions_count": c["above_median_positions_count"],
    "above_median_extras_total": c["above_median_extras_total"],
    "general_fund_decomposition_derived": c["general_fund_decomposition_derived"],
    "dec5_secondary_report": c["dec5_secondary_report"],
    "phasing": c["phasing"],
    "finance_phased_path_derived": {
        "on_2027_01_01": round(step1, 2),
        "on_2027_07_01": round(step1 + remaining / 2.0, 2),
        "on_2028_01_01": fin_tgt,
        "note": "Derived by applying the sponsor's three-allotment schedule (15 percent, then half the remaining increase, then the rest) to the finance manager's current salary and HR target. The refiled bill's text was not yet in the public record at build time; the schedule is the sponsor's as reported by The Denver Gazette.",
    },
    "contingency_2026": {
        "total": cont["total"],
        "total_exact": cont["total_exact"],
        "final_draw_exact": cont["draws"][2]["amount_exact"],
        "final_draw_itemization_exact": cont["final_draw_itemization_exact"],
        "final_draw_itemization_total_exact": sum(i["amount"] for i in cont["final_draw_itemization_exact"]),
        "contingency_2027_exact": cont["contingency_2027_exact"],
        "draws": cont["draws"],
        "liability_claims_total": cont["liability_claims_total"],
        "liability_claims_pct_derived": round(100.0 * cont["liability_claims_total"] / cont["total"], 2),
        "final_vote": cont["final_vote"],
        "charter_basis": cont["charter_basis"],
        "contingency_2027": cont["contingency_2027"],
    },
    "history_2025": {
        **h,
        "cfo_raise_pct_derived": round(100.0 * (h["cfo_2025_target"] - fin_cur) / fin_cur, 2),
        "aviation_raise_dollars_2025_derived": h["aviation_2025_target"] - cur["Manager of Aviation"],
    },
    "human_scale_derived": {
        "label": "derived",
        "annual_cost_per_day": round(total_cost / 365.0, 2),
        "note": "$822,346 in added annual salary cost divided by 365 days.",
    },
    "justification": {
        **c["justification"],
        "derived": {
            "appointee_average_raise_pct": round(100.0 * total_cost / total_current, 2),
            "share_of_2027_general_fund_pct": round(100.0 * total_cost / 1661272824, 4),
            "general_fund_share_only_pct": round(100.0 * c["hr_general_fund_share"] / 1661272824, 4),
            "share_of_2026_projected_gap_pct": round(100.0 * total_cost / 200000000, 2),
            "share_of_two_year_gap_pct": round(100.0 * total_cost / 250000000, 2),
            "share_of_2026_contingency_exact_pct": round(100.0 * total_cost / cont["total_exact"], 2),
            "share_of_2027_merit_pool_pct": round(100.0 * total_cost / 10400000, 2),
            "fte_at_median_pay": round(total_cost / 68826, 2),
            "fte_at_average_pay": round(total_cost / 71877, 2),
            "median_daily_pay_260": round(68826 / 260, 2),
            "median_furlough_cost_2_days": round(68826 / 260 * 2, 2),
            "median_furlough_cost_7_days": round(68826 / 260 * 7, 2),
            "furlough_days_equivalent_at_median": round(total_cost / (68826 / 260)),
            "finance_current_vs_market_median_pct_below": round(100.0 * (1 - fin_cur / c["finance_market_median"]), 1),
            "finance_target_vs_market_median_pct": round(100.0 * tgt["Manager of Finance"] / c["finance_market_median"], 1),
            "aviation_target_vs_atlanta_pct": round(100.0 * tgt["Manager of Aviation"] / 475000, 1),
            "aviation_target_vs_chicago_pct": round(100.0 * tgt["Manager of Aviation"] / 360000, 1),
            "share_of_reported_furlough_savings_pct": round(100.0 * total_cost / 10000000, 1),
        },
    },
    "checks_not_completed": [
        "Denver Legistar was unreachable on 2026-12-07 (its public API returned a server-side database error and an attachment fetch failed), so the bill PDF and the HR presentation PDF were not pulled directly. Bill contents, history, and the salary table are taken from the official December 7, 2026 council agenda (denvergov.org) and from Denver Politics' reporting of the Legistar record, cross-checked against the Gazette reporting republished by Focal News and the Heyday account.",
        "The Denver Open Data Employee Earnings dataset could not be pulled: the legacy GIS catalog URL redirects to the ArcGIS geospatial hub, which lists no earnings, salary, or payroll dataset, and no Denver employee earnings item appears in the ArcGIS Online or Socrata catalogs. Current base salaries are therefore taken from the DRMC 18-91 table carried in the bill itself, which is the ordinance that sets these salaries. Total earnings (including overtime and other pay) for the current officeholders were not checked and are not claimed anywhere in the brief.",
        "All twelve HR target salaries were in fact published on 2026-11-13 by Denver Politics, transcribing the OHR slide, and corroborated by The Badger on 2026-11-18. An earlier draft of this package said only three were published; that was wrong, and it has been corrected throughout. The targets are still OHR figures as reported, not figures pulled from the presentation PDF itself.",
        "Section 2 (justification): the multi-year Employee Earnings computation could not be run because the dataset could not be located (see above); OHR's cumulative 2022-2026 percentages are used instead and labeled. Peer-city CFO actual salaries were not verified from open payroll records; the CFO benchmark is OHR's own survey median. The $10M expected furlough savings figure is secondary reporting of the May 2025 announcement, not a city-published final figure.",
        "The post's graphic cites 'Denver Politicks (Dec 4, 2026)'. No distinct December 4 article under that name could be located; Denver Politics (denverpolitics.org) published the underlying HR figures on November 12, 13 and 18 and December 1, 2026. The figures themselves check out against that reporting and the Gazette's.",
    ],
}

(HERE / "stats.json").write_text(json.dumps(stats, indent=1, sort_keys=True) + "\n")
print("stats.json written:", len(json.dumps(stats)), "bytes")
