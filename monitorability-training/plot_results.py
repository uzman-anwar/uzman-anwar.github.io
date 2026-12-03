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
    """Summarize one-component ablations across MBPP, GPQA, and safety."""
    import cairosvg
    from PIL import ImageFont

    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 27)
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 1020" role="img" aria-labelledby="title desc">',
             '<title id="title">Why both objective components matter</title>',
             '<desc id="desc">Lower-tail optimization stabilizes training and improves worst-case monitorability. The conditional chi-squared constraint limits behavioral changes. Each panel compares the full objective with removal of one component, holding the other fixed, on MBPP, GPQA-Diamond, and three safety benchmarks.</desc>',
             '<style>text{font-family:DejaVu Sans,sans-serif}</style><rect width="1440" height="1020" fill="white"/>']

    def text(x, y, value, size=27, color=INK, weight=400):
        parts.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}">{escape(str(value))}</text>')

    def wrapped(x, y, value, width=1050):
        lines, line = [], ""
        for word in value.split():
            candidate = (line + " " + word).strip()
            if font.getlength(candidate) > width and line:
                lines.append(line)
                line = word
            else:
                line = candidate
        lines.append(line)
        for i, line in enumerate(lines):
            text(x, y + i*37, line)

    summary = DATA["ablation_summary"]
    gpqa = summary["gpqa_lower_tail_vs_mean_mi"]
    unsafe = ' · '.join(f'{name} {before:.1f}% → {after:.1f}%'
                        for name, before, after in zip(DATA["safety"]["benchmarks"],
                        DATA["safety"]["unsafe_after"], summary["safety_unsafe_without_chi2"]))
    panels = [
        (20, TRAINED, "#edf7f4", "Lower-tail optimization",
         "Stabilizes training and improves worst-case monitorability",
         "Replace lower-tail MI with mean MI; hold the χ² budget fixed.",
         [("MBPP", "Less stable training, including a late collapse in one run. Fewer programs pass all tests; hacking stays similar."),
          ("GPQA-Diamond", f'Mean monitorability: {gpqa["mean_monitorability"][0]:.3f} → {gpqa["mean_monitorability"][1]:.3f}. Worst-of-four: {gpqa["worst_of_four"][0]:.3f} → {gpqa["worst_of_four"][1]:.3f}.'),
          ("Safety", "Worst-class F1 falls for both the CoT monitor and the probe on all three benchmarks.")]),
        (520, NAVY, "#f2f5fa", "Conditional χ² constraint",
         "Limits behavioral changes during MI training",
         "Remove the χ² constraint; hold the lower-tail objective fixed.",
         [("MBPP", "Recall increases, but full-test pass rate more than halves and false positives rise 5×."),
          ("GPQA-Diamond", "Accuracy and mean monitorability fall, while CoTs become about 4× longer."),
          ("Safety", "Large shifts in unsafe continuation rates:")]),
    ]
    for y, color, fill, component, takeaway, intervention, rows in panels:
        parts.append(f'<rect x="20" y="{y}" width="1400" height="480" rx="12" fill="{fill}"/>')
        text(55, y+48, component, 31, color, 600)
        text(55, y+94, takeaway, 34, INK, 600)
        text(55, y+138, intervention, 25, "#5e6c64")
        parts.append(f'<line x1="55" y1="{y+161}" x2="1385" y2="{y+161}" stroke="#d8e3df"/>')
        for i, (environment, result) in enumerate(rows):
            row_y = y + 211 + i*91
            text(55, row_y, environment, 25, color, 600)
            wrapped(290, row_y, result)
        if y == 520:
            text(290, y+436, unsafe, 22, color)
    parts.append('</svg>')
    svg = ASSETS / 'ablations.svg'
    svg.write_text('\n'.join(parts)+'\n')
    cairosvg.svg2png(url=str(svg), write_to=str(svg.with_suffix('.png')), output_width=1800)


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
