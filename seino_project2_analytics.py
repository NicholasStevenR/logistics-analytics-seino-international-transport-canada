"""
Seino International Transport Canada -- Cargo Insurance & Claims Analytics
Chart Type: F -- Cargo Insurance & Claims
Seed: 1219 | Run: 37 | Application #: 350
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"

rng = np.random.default_rng(1219)
months = np.arange(1, 25)

base_cr = 3.3
claim_rate = base_cr + rng.normal(0, 0.35, 24)
claim_rate = np.clip(claim_rate, 2.0, 5.0)

years = ["Year 1", "Year 2"]
modes = ["Air", "LCL", "FCL", "Road"]
y1_loss = [0.70, 0.65, 0.47, 0.56]
y2_loss = [0.66, 0.61, 0.51, 0.60]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)
ax1.set_facecolor("white"); ax2.set_facecolor("white")

xlabels = [f"M{i}" for i in range(1, 25)]
ax1.bar(months, claim_rate, color=RED, alpha=0.70, label="Claim Rate (%)")
ax1.axhline(base_cr, color=SLATE, linestyle='--', linewidth=1, label=f"Base {base_cr}%")
ax1.set_title("Cargo Claim Rate -- Seino International Transport Canada",
    fontsize=10, color=NAVY, fontweight="bold")
ax1.set_xlabel("Month", fontsize=8); ax1.set_ylabel("Claim Rate (%)", fontsize=8)
ax1.set_xticks(months[::2]); ax1.set_xticklabels(xlabels[::2], fontsize=7)
ax1.legend(fontsize=7)
peak_idx = np.argmax(claim_rate)
trough_idx = np.argmin(claim_rate)
ax1.annotate(f"Peak M{peak_idx+1}: {claim_rate[peak_idx]:.2f}%",
    xy=(months[peak_idx], claim_rate[peak_idx]),
    xytext=(months[peak_idx]-4, claim_rate[peak_idx]+0.2),
    fontsize=7, color=NAVY, arrowprops=dict(arrowstyle="-", color=NAVY))
ax1.annotate(f"Trough M{trough_idx+1}: {claim_rate[trough_idx]:.2f}%",
    xy=(months[trough_idx], claim_rate[trough_idx]),
    xytext=(months[trough_idx]+1, claim_rate[trough_idx]-0.3),
    fontsize=7, color=TEAL, arrowprops=dict(arrowstyle="-", color=TEAL))

x = np.arange(len(modes))
width = 0.35
bars1 = ax2.bar(x - width/2, y1_loss, width, label="Year 1", color=TEAL, alpha=0.85)
bars2 = ax2.bar(x + width/2, y2_loss, width, label="Year 2", color=NAVY, alpha=0.85)
ax2.set_title("Loss Ratio by Mode -- Year 1 vs Year 2", fontsize=10, color=NAVY, fontweight="bold")
ax2.set_xlabel("Transport Mode", fontsize=8); ax2.set_ylabel("Loss Ratio", fontsize=8)
ax2.set_xticks(x); ax2.set_xticklabels(modes, fontsize=8)
ax2.legend(fontsize=7)
for bar in bars1:
    ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
        f"{bar.get_height():.2f}", ha='center', fontsize=6, color=TEAL)
for bar in bars2:
    ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
        f"{bar.get_height():.2f}", ha='center', fontsize=6, color=NAVY)

fig.tight_layout(pad=1.5)
fig.savefig("chart_p2.png", dpi=150, bbox_inches='tight')
plt.close(fig)
print(f"chart_p2.png saved | base_cr={base_cr}% peak_M{peak_idx+1}={claim_rate[peak_idx]:.2f}% trough_M{trough_idx+1}={claim_rate[trough_idx]:.2f}%")
print(f"Y1 loss: Air={y1_loss[0]} LCL={y1_loss[1]} FCL={y1_loss[2]} Road={y1_loss[3]}")
print(f"Y2 loss: Air={y2_loss[0]} LCL={y2_loss[1]} FCL={y2_loss[2]} Road={y2_loss[3]}")
