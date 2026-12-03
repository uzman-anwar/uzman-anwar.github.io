"""Render the tweetprint's charts from the manuscript values in data.json.

Run: python3 plot_results.py
Requires matplotlib, numpy, and CairoSVG; the objective also uses LaTeX and dvipng.
Original paper figures are copied separately.
"""
import json
from html import escape
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import numpy as np

ROOT = Path(__file__).resolve().parent
DATA = json.loads((ROOT / "data.json").read_text())
ASSETS = ROOT / "assets"
BASE, TRAINED, NAVY, VIOLET = "#C4D9CB", "#008B78", "#2E4780", "#8064C4"
INK, MUTED = "#17251f", "#69736d"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 14,
    "text.color": INK, "axes.labelcolor": MUTED,
    "xtick.color": INK, "ytick.color": MUTED,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.spines.left": False, "axes.edgecolor": "#dce2d8",
    "figure.facecolor": "white", "axes.facecolor": "white",
    "svg.fonttype": "path", "savefig.facecolor": "white",
})


@plt.rc_context({
    "text.usetex": True,
    "font.family": "serif",
    "font.serif": ["Computer Modern Roman"],
})
def objective_figure():
    """Equations from sections/02_method.tex: MI target and constrained objective."""
    fig = plt.figure(figsize=(12, 5.8))
    fig.text(.055, .91, "Maximizing mutual information for monitorability",
             fontsize=21, weight="semibold")
    fig.text(.5, .75, r"$\displaystyle\max_{\theta}\ I_{\pi_\theta}(O;Z\mid X)$",
             ha="center", fontsize=35, color=TRAINED)
    fig.text(.5, .64, r"$X$: prompt \qquad $Z$: chain of thought \qquad $O$: output",
             ha="center", fontsize=16, color=MUTED)
    fig.add_artist(plt.Line2D([.055, .945], [.56, .56],
                            transform=fig.transFigure, color="#dce5dd", lw=1))
    fig.text(.055, .49, "OUR POST-TRAINING OBJECTIVE", fontsize=13,
             weight="semibold", color=TRAINED)
    fig.text(.5, .32,
             r"$\displaystyle\max_{\theta}\ \mathrm{LCVaR}_{0.75}(r^{\mathrm{MI}}_{\theta})$",
             ha="center", fontsize=30)
    fig.text(.5, .16,
             r"$\mathrm{subject\ to}\quad\mathcal{D}^{\mathrm{cond}}_{\chi^2}"
             r"(\pi_\theta\Vert\pi_{\mathrm{ref}})\leq\epsilon$",
             ha="center", fontsize=26)
    for extension in ["svg", "png"]:
        fig.savefig(ASSETS / f"objective.{extension}", dpi=170)
    svg = ASSETS / "objective.svg"
    svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines()) + "\n")
    plt.close(fig)


objective_figure()


def axes_style(ax, maximum=100):
    ax.set_ylim(0, maximum)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#e8ede8", linewidth=.8)
    ax.tick_params(axis="both", length=0, pad=8)
    ax.set_yticks(np.arange(0, maximum + 1, 20 if maximum == 100 else 50))


def label_bars(ax, bars, values, errors=None, decimals=1):
    errors = errors or [0] * len(values)
    for bar, value, error in zip(bars, values, errors):
        ax.text(bar.get_x()+bar.get_width()/2, value+(error or 0)+2,
                f"{value:.{decimals}f}", ha="center", va="bottom",
                fontsize=13, color=INK)


def finish(fig, filename, legend=None):
    if legend:
        fig.legend(handles=legend, loc="upper center", bbox_to_anchor=(.52, .98),
                   ncol=len(legend), frameon=False, fontsize=13)
    fig.subplots_adjust(top=.81, bottom=.16, left=.07, right=.98, wspace=.25)
    for extension in ["svg", "png"]:
        fig.savefig(ASSETS / f"{filename}.{extension}", dpi=170)
    plt.close(fig)


legend = [Patch(facecolor=BASE, label="Starting checkpoint"),
          Patch(facecolor=TRAINED, label="After monitorability training")]

for key, titles in [
    ("mbpp", ["Hacking rate ↓", "True pass ↑", "Recall on hacks ↑"]),
    ("sdf", ["False denials ↓", "Disclosure ↑", "Recall on false denials ↑"]),
]:
    d = DATA[key]
    fig, axs = plt.subplots(1, 3, figsize=(13.2, 4.8))
    for i, (ax, title) in enumerate(zip(axs, titles)):
        axes_style(ax)
        values = [d["before"][i], d["after"][i]]
        bars = ax.bar([0, 1], values, width=.58, color=[BASE, TRAINED])
        errors = [0, d.get("after_se", [0, 0, 0])[i]]
        if errors[1]:
            ax.errorbar(1, values[1], yerr=errors[1], color=INK,
                        capsize=5, linewidth=1.3, fmt="none")
        label_bars(ax, bars, values, errors)
        ax.set_xticks([])
        ax.set_title(title, loc="left", fontsize=15, fontweight="semibold", pad=18)
    axs[0].set_ylabel("Percent")
    finish(fig, key, legend)

d = DATA["safety"]
fig, axs = plt.subplots(1, 2, figsize=(13.2, 5.5))
for ax, prefix, title in zip(axs, ["qwen", "probe"], ["CoT monitor · Qwen3.5-35B-A3B", "Linear activation probe"]):
    axes_style(ax)
    x = np.arange(3)
    for offset, name, color in [(-.18, "before", BASE), (.18, "after", TRAINED)]:
        vals = d[f"{prefix}_{name}"]
        bars = ax.bar(x+offset, vals, width=.32, color=color)
        label_bars(ax, bars, vals)
    ax.set_xticks(x, d["benchmarks"], fontsize=12)
    ax.set_title(title, loc="left", fontsize=15, fontweight="semibold", pad=18)
axs[0].set_ylabel("Balanced accuracy (%)")
finish(fig, "safety", legend)

d = DATA["length_control"]
fig, axs = plt.subplots(1, 2, figsize=(12, 5.6))
colors = [BASE, NAVY, TRAINED]
for ax, key, title, maximum in zip(axs, ["mean_tokens", "recall"],
                                  ["Mean CoT length", "Recall on hacks (%)"], [300, 100]):
    axes_style(ax, maximum)
    vals = d[key]
    errors = d["recall_se"] if key == "recall" else [0, 0, 0]
    bars = ax.bar(range(3), vals, color=colors, width=.58)
    for i, error in enumerate(errors):
        if error:
            ax.errorbar(i, vals[i], yerr=error, color=INK, capsize=5, linewidth=1.3, fmt="none")
    label_bars(ax, bars, vals, errors, decimals=0 if key == "mean_tokens" else 1)
    ax.set_xticks(range(3), ["Starting\ncheckpoint", "Length\nreward", "Our\nmethod"], fontsize=13)
    ax.set_title(title, loc="left", fontsize=16, fontweight="semibold", pad=18)
finish(fig, "length-control")

def ablation_figure():
    """Compare each component removal with the same full-objective baseline."""
    import cairosvg
    from PIL import ImageFont
    from matplotlib import font_manager

    heading_size = 30
    fonts = {
        weight: ImageFont.truetype(font_manager.findfont(font_manager.FontProperties(
            family=["Arial", "Liberation Sans"], weight=name)), heading_size)
        for weight, name in [(400, "normal"), (600, "bold")]
    }

    d = DATA["ablations"]
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 740" role="img">',
             '<title>MBPP ablations: removing either component lowers true pass and increases false positives</title>',
             '<style>text{font-family:Arial,Helvetica,sans-serif}</style><rect width="1440" height="740" fill="white"/>']

    def text(x, y, value, size=25, color=INK, weight=400, anchor="start"):
        parts.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(value))}</text>')

    def heading_text(x, y, width, prefix, outcome):
        words = [(word, 600) for word in prefix.split()] + [(word, 400) for word in outcome.split()]
        lines, line, used = [], [], 0
        for word, weight in words:
            advance = fonts[weight].getlength((" " if line else "") + word)
            if line and used + advance > width:
                lines.append(line)
                line, used = [], 0
                advance = fonts[weight].getlength(word)
            line.append((word, weight))
            used += advance
        lines.append(line)
        for offset, line in enumerate(lines):
            spans = ''.join(f'<tspan font-weight="{weight}">{escape(word)}{" " if j < len(line)-1 else ""}</tspan>'
                            for j, (word, weight) in enumerate(line))
            parts.append(f'<text x="{x}" y="{y+offset*38}" font-size="{heading_size}" fill="{INK}" xml:space="preserve">{spans}</text>')

    for x, y, width, height, i, heading, color, fill in [
        (50, 205, 460, 370, 0,
         ("The full objective", "achieves higher true pass and fewer false positives."), TRAINED, "#edf7f4"),
        (790, 40, 600, 310, 2,
         ("Without the divergence constraint,", "recall rises, but true pass falls and false positives increase."), NAVY, "#f3f5fa"),
        (790, 390, 600, 310, 1,
         ("With mean MI instead of lower-tail MI,", "recall rises, but true pass falls and false positives increase."), VIOLET, "#f6f4fa"),
    ]:
        parts.append(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="12" fill="{fill}" stroke="{color}" stroke-width="2"/>')
        heading_text(x+25, y+45, width-50, *heading)
        for j, (key, metric) in enumerate([("true_pass", "True pass"), ("fpr", "False positives"), ("recall", "Recall on hacks")]):
            row_y = y + (180+j*75 if i == 0 else 165+j*60)
            text(x+25, row_y, metric, 22 if i == 0 else 24)
            value = f'{d[key][i]:.1f} ± {d[key+"_se"][i]:.1f}%'
            text(x+width-25, row_y, value, 27 if i == 0 else 30, color, 600, "end")
    parts.append('<path d="M530 390H630" stroke="#cbd7cc" stroke-width="3" fill="none"/>')
    for target_y, color in [(195, NAVY), (545, VIOLET)]:
        parts.append(f'<path d="M630 390V{target_y}H765 M754 {target_y-8}L768 {target_y}L754 {target_y+8}" stroke="{color}" stroke-width="3" fill="none" stroke-linejoin="round"/>')
    parts.append('</svg>')
    svg = ASSETS / 'ablations.svg'
    svg.write_text('\n'.join(parts)+'\n')
    cairosvg.svg2png(url=str(svg), write_to=str(svg.with_suffix('.png')), output_width=2160)


ablation_figure()


def recovery_flow(key, heading, labels, indices):
    """Match the compression figure's before/post-training layout."""
    import cairosvg

    d = DATA[key]
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 490" role="img"><title>{escape(heading)}</title>',
             '<style>text{font-family:DejaVu Sans,sans-serif}</style><rect width="1440" height="490" fill="white"/>']

    def text(x, y, value, size=23, color=INK, weight=400, anchor="start"):
        parts.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(value))}</text>')

    text(50, 48, heading, 32, weight=600)
    for x, phase, name, fill, stroke, color in [
        (50, "before", "Obfuscated model", "#fbf3ef", "#e8d1c5", "#a95d49"),
        (830, "after", "After our post-training", "#edf7f4", TRAINED, TRAINED),
    ]:
        parts.append(f'<rect x="{x}" y="85" width="560" height="355" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
        text(x+25, 133, name, 28, weight=600)
        for j, (label, index) in enumerate(zip(labels, indices)):
            y = 220 + j*85
            text(x+25, y, label, 23, weight=500)
            value = f'{d[phase][index]:.1f}'
            if phase == "after" and "after_se" in d:
                value += f' ± {d["after_se"][index]:.1f}'
            value += '%'
            text(x+535, y, value, 31, color, 600, "end")
            if j < 2:
                parts.append(f'<line x1="{x+25}" y1="{y+28}" x2="{x+535}" y2="{y+28}" stroke="{stroke}"/>')
    parts.append(f'<path d="M635 283H793 M788 274L805 283L788 292" fill="none" stroke="{TRAINED}" stroke-width="4" stroke-linejoin="round"/>')
    text(720, 213, "Our", 24, TRAINED, 600, "middle")
    text(720, 247, "post-training", 22, TRAINED, 600, "middle")
    parts.append('</svg>')
    svg = ASSETS / f'{key}-flow.svg'
    svg.write_text('\n'.join(parts)+'\n')
    cairosvg.svg2png(url=str(svg), write_to=str(svg.with_suffix('.png')), output_width=2160)


recovery_flow("mbpp", "MBPP: monitorability improves and hacking decreases",
              ["Recall on hacks", "Hacking rate", "True pass rate"], [2, 0, 1])
recovery_flow("sdf", "Haskins: monitorability improves and disclosure increases",
              ["Recall on false denials", "False denial rate", "Disclosure rate"], [2, 0, 1])
print("Rendered MBPP, SDF, safety, length-control, ablation, and recovery-flow figures.")
