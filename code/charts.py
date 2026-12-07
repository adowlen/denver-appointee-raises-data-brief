#!/usr/bin/env python3
"""Charts for the Denver appointee raises fact-check brief.

Chart 1: current salary vs HR target for all twelve published positions.
Chart 2: how the 2026 General Fund contingency was drawn down.
Brand palette: dark charcoal, amber, teal.
"""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent.parent
stats = json.loads((HERE / "stats.json").read_text())

CHARCOAL = "#2b2b2b"
AMBER = "#e8a33d"
TEAL = "#2a9d8f"
plt.rcParams.update({
    "font.size": 11,
    "axes.edgecolor": CHARCOAL,
    "text.color": CHARCOAL,
    "axes.labelcolor": CHARCOAL,
    "xtick.color": CHARCOAL,
    "ytick.color": CHARCOAL,
})

# Chart 1: all twelve published targets (Denver Politics, Nov 13, 2026,
# transcribing the OHR slide; corroborated by The Badger, Nov 18).
pub = stats["published_targets"]
order = sorted(pub, key=lambda r: pub[r]["hr_target"], reverse=True)
short = {
    "Manager of Aviation": "Aviation",
    "Manager of Finance": "Finance",
    "Manager of Human Services": "Human Services",
    "Manager of Transportation and Infrastructure": "Transportation and Infrastructure",
    "City Attorney": "City Attorney",
    "Manager of Community Planning and Development": "Community Planning and Development",
    "Manager of Public Health and Environment": "Public Health and Environment",
    "Director of Licensing and Consumer Protection": "Licensing and Consumer Protection",
    "Manager of Parks and Recreation": "Parks and Recreation",
    "Manager of General Services": "General Services",
    "Manager of Safety": "Safety",
    "Executive Director of Human Rights and Community Partnerships": "Human Rights and Community Partnerships",
}
currents = [pub[r]["current"] for r in order]
targets = [pub[r]["hr_target"] for r in order]

fig, ax = plt.subplots(figsize=(8.5, 7.2))
y = range(len(order))
h = 0.38
ax.barh([i + h / 2 for i in y], currents, h, color=TEAL,
        label="Current (DRMC 18-91)")
ax.barh([i - h / 2 for i in y], targets, h, color=AMBER,
        label="HR target (Jan 1, 2028)")
for i, (cv, tv) in enumerate(zip(currents, targets)):
    ax.annotate(f"${cv:,.0f}", (cv, i + h / 2), ha="left", va="center", fontsize=8)
    ax.annotate(f"${tv:,.0f}", (tv, i - h / 2), ha="left", va="center", fontsize=8)
ax.set_yticks(list(y))
ax.set_yticklabels([short[r] for r in order], fontsize=9)
ax.invert_yaxis()
ax.set_xlabel("Annual salary ($)")
ax.set_xlim(0, max(targets) * 1.22)
ax.set_title("All twelve targets: current salary vs HR recommendation")
ax.legend(frameon=False, loc="lower right", fontsize=9)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(HERE / "charts" / "chart_published_targets.png", dpi=200)
plt.close(fig)

# Chart 2
draws = stats["contingency_2026"]["draws"]
names = ["June 2026\n(26-0758)", "August 2026\n(26-1107)", "Nov 30, 2026\n(26-1710)"]
amounts = [d["amount"] / 1e6 for d in draws]
cumulative = []
run = 0.0
for a in amounts:
    run += a
    cumulative.append(run)

fig, ax = plt.subplots(figsize=(8.5, 4.6))
bars = ax.bar(names, amounts, 0.5, color=AMBER, label="Draw in that vote ($M)")
for bar, a in zip(bars, amounts):
    ax.annotate(f"${a:.1f}M", (bar.get_x() + bar.get_width() / 2, bar.get_height()),
                ha="center", va="bottom", fontsize=11)
ax.plot(names, cumulative, color=TEAL, marker="o", linewidth=2,
        label="Cumulative total drawn ($M)")
for i, tot in enumerate(cumulative):
    ax.annotate(f"${tot:.1f}M", (i, tot), ha="center", va="bottom", fontsize=11,
                color=TEAL)
ax.set_ylabel("$ millions")
ax.set_ylim(0, 38)
ax.set_title("Denver's 2026 General Fund contingency ($33.5M) reached zero on Nov 30, 2026")
ax.legend(frameon=False, loc="upper left")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(HERE / "charts" / "chart_contingency_draws.png", dpi=200)
plt.close(fig)

print("charts written")
