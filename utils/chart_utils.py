"""
Chart utilities
----------------
Small helper functions that use Matplotlib to render simple charts
(bar / line) for the Calculation Center and Report pages, returned
as base64-encoded PNG strings so they can be embedded directly in
HTML with <img src="data:image/png;base64,...">.
"""

import io
import base64
import matplotlib
matplotlib.use("Agg")  # non-interactive backend, required for Flask/server use
import matplotlib.pyplot as plt

# A simple color palette consistent with the Bootstrap theme used in the UI
PALETTE = ["#f7931e", "#2e5aac", "#2ea043", "#d1453d", "#8957e5", "#0d9488"]


def _fig_to_base64(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", bbox_inches="tight", dpi=110, transparent=True)
    plt.close(fig)
    buf.seek(0)
    return base64.b64encode(buf.read()).decode("utf-8")


def bar_chart(labels, values, title="", ylabel="Energy (kWh)"):
    fig, ax = plt.subplots(figsize=(5.5, 3.4))
    colors = [PALETTE[i % len(PALETTE)] for i in range(len(labels))]
    ax.bar(labels, values, color=colors)
    ax.set_title(title, fontsize=11)
    ax.set_ylabel(ylabel, fontsize=9)
    ax.tick_params(axis="x", labelrotation=30, labelsize=8)
    ax.tick_params(axis="y", labelsize=8)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    return _fig_to_base64(fig)


def line_chart(x_values, y_values, title="", xlabel="", ylabel=""):
    fig, ax = plt.subplots(figsize=(5.5, 3.4))
    ax.plot(x_values, y_values, marker="o", color=PALETTE[1], linewidth=2)
    ax.set_title(title, fontsize=11)
    ax.set_xlabel(xlabel, fontsize=9)
    ax.set_ylabel(ylabel, fontsize=9)
    ax.tick_params(labelsize=8)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(alpha=0.25)
    fig.tight_layout()
    return _fig_to_base64(fig)


def pie_chart(labels, values, title=""):
    fig, ax = plt.subplots(figsize=(4.5, 3.6))
    colors = [PALETTE[i % len(PALETTE)] for i in range(len(labels))]
    ax.pie(values, labels=labels, autopct="%1.1f%%", colors=colors,
           textprops={"fontsize": 8})
    ax.set_title(title, fontsize=11)
    fig.tight_layout()
    return _fig_to_base64(fig)
