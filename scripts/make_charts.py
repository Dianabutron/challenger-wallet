"""
Charts for the case study "A challenger mobile wallet for Bolivia".

Source data: Banco Central de Bolivia (BCB)
  - Informe de Vigilancia del Sistema de Pagos 2025
  - Informe de Estabilidad Financiera, julio 2026
  - Boletines mensuales del sistema de pagos (dic. 2025, jun. 2026)
Retrieved 2026-12-01. Every figure is as published; none is estimated.

Usage:  python scripts/make_charts.py
Output: four .svg files in charts/
"""

import csv
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "charts")
os.makedirs(OUT, exist_ok=True)

# --- Look and feel -----------------------------------------------------------

INK = "#1A1A1A"
MUTED = "#6B6B6B"
GRID = "#E6E6E6"
ACCENT = "#C1440E"      # billetera movil
NEUTRAL = "#8A8A8A"     # OETF
FADE = "#B9B9B9"        # tarjetas

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "text.color": INK,
    "axes.labelcolor": MUTED,
    "axes.edgecolor": GRID,
    "axes.linewidth": 0.8,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "svg.fonttype": "none",   # keep text as text, so labels stay editable
    "figure.dpi": 100,
})

SOURCE = "Fuente: Banco Central de Bolivia. Consultado el 1 de diciembre de 2026."


def style(ax, title, subtitle=None):
    ax.set_title(title, loc="left", fontsize=13, fontweight="bold", pad=30 if subtitle else 10)
    if subtitle:
        ax.text(0, 1.045, subtitle, transform=ax.transAxes, fontsize=9.5, color=MUTED)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def save(fig, name, source_y=-0.14):
    fig.axes[0].text(0, source_y, SOURCE, transform=fig.axes[0].transAxes,
                     fontsize=7.5, color=MUTED, va="top")
    fig.savefig(os.path.join(OUT, name), format="svg", bbox_inches="tight", transparent=True)
    plt.close(fig)
    print("wrote", name)


def millions(x, _):
    return f"{x/1_000_000:,.0f}".replace(",", " ")


# --- Data --------------------------------------------------------------------

with open(os.path.join(ROOT, "data", "data_bcb.csv"), newline="", encoding="utf-8") as fh:
    rows = list(csv.DictReader(fh))

years = [int(r["year"]) for r in rows]
wallet_value = [float(r["wallet_value_bs_mm"]) for r in rows]
wallet_ops = [float(r["wallet_ops"]) for r in rows]
oetf_ops = [float(r["oetf_ops"]) for r in rows]
card_ops = [float(r["card_ops"]) for r in rows]


# --- 1. Mobile wallet value, 2022-2025 ---------------------------------------

fig, ax = plt.subplots(figsize=(7.2, 4.2))
bars = ax.bar([str(y) for y in years], wallet_value, color=ACCENT, width=0.58)
bars[-1].set_color(ACCENT)
for b, v in zip(bars, wallet_value):
    ax.annotate(f"{v:,.0f}".replace(",", " "), (b.get_x() + b.get_width() / 2, v),
                ha="center", va="bottom", fontsize=9.5, fontweight="bold", xytext=(0, 3),
                textcoords="offset points")
style(ax, "La billetera móvil se multiplicó por 16 en tres años",
      "Valor de las operaciones con billetera móvil, en millones de bolivianos")
ax.set_ylim(0, max(wallet_value) * 1.16)
ax.set_yticks([])
ax.grid(False)
ax.spines["left"].set_visible(False)
save(fig, "01-valor-billetera-movil.svg", source_y=-0.11)


# --- 2. Operations by instrument, 2022-2025 ----------------------------------

fig, ax = plt.subplots(figsize=(7.2, 4.4))
series = [
    ("Transferencias electrónicas (OETF)", oetf_ops, NEUTRAL),
    ("Billetera móvil", wallet_ops, ACCENT),
    ("Tarjetas electrónicas", card_ops, FADE),
]
for label, vals, color in series:
    ax.plot(years, vals, color=color, linewidth=2.2, marker="o", markersize=4.5,
            markerfacecolor="white", markeredgewidth=1.8, label=label, zorder=3)
    ax.annotate(label, (years[-1], vals[-1]), xytext=(8, 0), textcoords="offset points",
                va="center", fontsize=9, color=color, fontweight="bold")
style(ax, "Las tarjetas caen mientras lo digital se acelera",
      "Número de operaciones por instrumento, en millones")
ax.yaxis.set_major_formatter(FuncFormatter(millions))
ax.set_xticks(years)
ax.set_xlim(2021.85, 2025.9)
ax.margins(y=0.14)
save(fig, "02-operaciones-por-instrumento.svg", source_y=-0.14)


# --- 3. Wallet vs cards, indexed 2022 = 100 ----------------------------------

fig, ax = plt.subplots(figsize=(7.2, 4.2))
w_idx = [v / wallet_ops[0] * 100 for v in wallet_ops]
c_idx = [v / card_ops[0] * 100 for v in card_ops]
ax.plot(years, w_idx, color=ACCENT, linewidth=2.4, marker="o", markersize=4.5,
        markerfacecolor="white", markeredgewidth=1.8, zorder=3)
ax.plot(years, c_idx, color=FADE, linewidth=2.4, marker="o", markersize=4.5,
        markerfacecolor="white", markeredgewidth=1.8, zorder=3)
ax.axhline(100, color=GRID, linewidth=1, zorder=1)
ax.annotate(f"Billetera móvil  ×{w_idx[-1]/100:.1f}", (years[-1], w_idx[-1]),
            xytext=(8, 0), textcoords="offset points", va="center",
            fontsize=9.5, color=ACCENT, fontweight="bold")
ax.annotate("Tarjetas  sin crecer", (years[-1], c_idx[-1]), xytext=(8, 0),
            textcoords="offset points", va="center", fontsize=9.5, color=MUTED,
            fontweight="bold")
style(ax, "Misma base, trayectorias opuestas",
      "Operaciones indexadas, 2022 = 100")
ax.set_xticks(years)
ax.set_xlim(2021.85, 2026.0)
ax.margins(y=0.12)
save(fig, "03-indexado-billetera-vs-tarjetas.svg", source_y=-0.14)


# --- 4. Wallet share of retail payments, H1 2025 vs H1 2026 ------------------

fig, ax = plt.subplots(figsize=(7.2, 3.4))
rows4 = [
    ("Participación en el número de operaciones", 37.0, 41.8),
    ("Participación en el valor", 4.2, 7.7),
]
for i, (label, a, b) in enumerate(rows4):
    ax.plot([a, b], [i, i], color=GRID, linewidth=3, solid_capstyle="round", zorder=1)
    ax.scatter([a], [i], s=70, color=FADE, zorder=3)
    ax.scatter([b], [i], s=70, color=ACCENT, zorder=3)
    ax.annotate(f"{a:.1f}%".replace(".", ","), (a, i), xytext=(0, 11),
                textcoords="offset points", ha="center", fontsize=9, color=MUTED)
    ax.annotate(f"{b:.1f}%".replace(".", ","), (b, i), xytext=(0, 11),
                textcoords="offset points", ha="center", fontsize=9.5,
                color=ACCENT, fontweight="bold")
    ax.text(-1.5, i, label, ha="right", va="center", fontsize=10, color=INK)

style(ax, "La billetera móvil gana terreno rápido",
      "Participación en los pagos minoristas: 1er semestre 2025 (gris) frente a 1er semestre 2026 (naranja)")
ax.set_ylim(-0.7, 1.7)
ax.set_yticks([])
ax.set_xlim(0, 46)
ax.set_xticks([0, 10, 20, 30, 40])
ax.set_xticklabels(["0%", "10%", "20%", "30%", "40%"])
ax.grid(axis="x", color=GRID, linewidth=0.8)
ax.grid(axis="y", visible=False)
for side in ("left",):
    ax.spines[side].set_visible(False)
save(fig, "04-participacion-pagos-minoristas.svg", source_y=-0.30)


print("\nDone. 4 charts in", OUT)
