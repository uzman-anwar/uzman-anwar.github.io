"""Render the tweetprint's diagrams and research charts: /usr/bin/python3 render_visuals.py."""
from pathlib import Path
from html import escape
import json

import cairosvg
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "assets"
DATA = json.loads((ROOT / "data.json").read_text())
INK, MUTED, LINE = "#17251F", "#65736D", "#DBE4DF"
SAGE, TEAL, NAVY, VIOLET, CORAL = "#C4D9CB", "#008B78", "#2E4780", "#8064C4", "#B85F49"
PALE, BLUE, PURPLE = "#EFF6F1", "#EEF1F8", "#F3EFF9"


class Slide:
    def __init__(self, name, title, subtitle="", height=630):
        self.name, self.height = name, height
        self.parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{height}" viewBox="0 0 1200 {height}">',
                      '<defs><marker id="arrow" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9" fill="none" stroke="#65736D" stroke-width="1.5"/></marker></defs>',
                      '<rect width="1200" height="100%" fill="white"/>']
        self.text(48, 64, title, 38)
        if subtitle:
            self.text(48, 106, subtitle, 23, MUTED)

    def text(self, x, y, lines, size=28, color=INK, weight=400, anchor="start", leading=None):
        if isinstance(lines, str):
            lines = [lines]
        for i, line in enumerate(lines):
            self.parts.append(f'<text x="{x}" y="{y+i*(leading or size*1.4)}" font-family="Arial, Liberation Sans, sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{color}">{escape(str(line))}</text>')

    def box(self, x, y, w, h, fill=PALE, stroke=LINE, radius=16):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')

    def line(self, x1, y1, x2, y2, color=LINE, width=2, arrow=False):
        marker = ' marker-end="url(#arrow)"' if arrow else ""
        self.parts.append(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{color}" stroke-width="{width}" fill="none"{marker}/>')

    def arrow(self, x1, y1, x2, y2):
        self.line(x1, y1, x2, y2, MUTED, 2.5, True)

    def footer(self, label):
        self.line(48, self.height - 55, 1152, self.height - 55)
        self.text(48, self.height - 24, label, 19, MUTED)

    def save(self):
        svg = "\n".join(self.parts) + "</svg>"
        (OUT / f"{self.name}.svg").write_text(svg)
        cairosvg.svg2png(bytestring=svg.encode(), write_to=str(OUT / f"{self.name}.png"))


def diagrams():
    s = Slide("opening", "")
    s.text(48, 70, "It is about time we started", 50)
    s.text(48, 132, "training for monitorability.", 50, TEAL)
    s.text(48, 182, "CoT and other forms of monitorability should be training targets.", 25, MUTED)
    for x, label, heading, body, fill, color in [
        (48, "THE PROBLEM", ["Capability-based", "trust is fraying"], ["Models can act without", "CoT and can conceal", "what monitors need."], BLUE, NAVY),
        (440, "WHY IT STILL HELPS", ["Models still", "“yap”"], ["They reveal useful", "information they", "could leave out."], PURPLE, VIOLET),
        (832, "WHAT FOLLOWS", ["Train that", "propensity"], ["Explicitly reward", "disclosure and", "cooperation."], PALE, TEAL)]:
        s.box(x, 225, 320, 290, fill)
        s.text(x+24, 268, label, 18, color, 600)
        s.text(x+24, 320, heading, 31, color, leading=39)
        s.text(x+24, 414, body, 25, leading=33)
    s.arrow(382, 370, 422, 370)
    s.arrow(774, 370, 814, 370)
    s.footer("Usman Anwar · Tim B Bakker")
    s.save()

    s = Slide("evasion", "Monitor evasion is already here.", "The capability-based case for trust is already fraying.")
    s.box(48, 153, 537, 347, BLUE)
    s.text(78, 198, "GPT-6-Astra · sandbagging", 29, NAVY)
    s.text(78, 292, "<11%", 80, NAVY)
    s.text(78, 342, ["CoT monitor recall", "on WMDP sandbagging"], 29)
    s.text(78, 447, "Explicit instruction to evade detection", 22, MUTED)
    s.box(615, 153, 537, 347, PURPLE)
    s.text(645, 198, "Argon · LinuxArena sabotage", 29, VIOLET)
    s.text(645, 292, "45.5%", 80, VIOLET)
    s.text(645, 342, ["Successful sabotage", "without detection"], 29)
    s.text(645, 447, ["Best elicitation; realistic combined", "CoT + action monitor"], 22, MUTED)
    s.footer("Elicited evasion in specific evaluations; these are not deployment-wide failure rates.")
    s.save()

    s = Slide("no-cot", "Consequential tasks can require little CoT.", "Argon · LinuxArena side-task completion")
    s.box(48, 153, 350, 252, BLUE)
    s.text(80, 199, "Without thinking", 28, NAVY)
    s.text(80, 310, "82%", 92, NAVY)
    s.box(426, 153, 350, 252, PALE)
    s.text(458, 199, "With thinking", 28, TEAL)
    s.text(458, 310, "85%", 92, TEAL)
    s.text(816, 193, "TASKS INCLUDE", 20, MUTED, 600)
    s.text(816, 241, ["Suppress clinical-trial", "safety alerts"], 25)
    s.text(816, 332, ["Falsify reports of", "adverse health events"], 25)
    s.text(48, 473, ["Limited CoT dependence does not mean", "limited consequences."], 34)
    s.footer("Reported point estimates; prompts selected separately for each thinking setting.")
    s.save()

    s = Slide("propensity", "Useful CoT need not be necessary CoT.", "Much of its value comes from models revealing information they could omit.")
    s.box(48, 236, 260, 138, BLUE)
    s.text(178, 294, ["The same", "capable model"], 31, NAVY, anchor="middle")
    s.line(308, 305, 378, 305, MUTED, 2.5)
    s.line(378, 224, 378, 412, MUTED, 2.5)
    s.arrow(378, 224, 465, 224)
    s.arrow(378, 412, 465, 412)
    s.box(490, 153, 662, 145, PALE)
    s.text(520, 198, "DEFAULT BEHAVIOR", 20, TEAL, 600)
    s.text(520, 253, "Externalizes useful reasoning", 33, TEAL)
    s.box(490, 340, 662, 145, PURPLE)
    s.text(520, 385, "ELICITED EVASION", 20, VIOLET, 600)
    s.text(520, 440, "Omits information a monitor needs", 31, VIOLET)
    s.footer("We argue that most practical value comes from this propensity to “yap”.")
    s.save()

    s = Slide("targets", "Two routes to better observability.", "Do we know in advance what a future monitor will need to detect?")
    for x, fill, color, label, heading, body, result in [
        (48, BLUE, NAVY, "KNOWN PROPERTY", "Train its verbalization", ["Example: evaluation awareness", "Reward disclosure of that property"], "Direct supervision"),
        (615, PALE, TEAL, "UNKNOWN FUTURE TARGET", "Preserve information", ["Keep the CoT informative about", "what the model actually does"], "A general training objective")]:
        s.box(x, 157, 537, 351, fill)
        s.text(x+30, 205, label, 21, color, 600)
        s.text(x+30, 273, heading, 33, color)
        s.text(x+30, 328, body, 26)
        s.line(x+30, 414, x+507, 414)
        s.text(x+30, 463, result, 27, color)
    s.footer("Both aim to expose information, while limiting changes to the behavior being monitored.")
    s.save()

    s = Slide("representation", "Make CoT useful for future monitoring tasks.", "A transfer-learning view: CoT is a representation shaped by training.")
    s.box(48, 195, 264, 145, BLUE)
    s.text(180, 254, ["Primary task", "Prompt X"], 30, NAVY, anchor="middle")
    s.arrow(329, 265, 401, 265)
    s.box(425, 195, 338, 145, PALE)
    s.text(594, 254, ["CoT Z", "Retain information"], 30, TEAL, anchor="middle")
    s.arrow(785, 265, 861, 265)
    s.box(884, 195, 268, 145, BLUE)
    s.text(1018, 254, ["Output O", "Actual behavior"], 30, NAVY, anchor="middle")
    s.arrow(594, 355, 594, 422)
    s.box(425, 447, 727, 87, PURPLE)
    s.text(788, 501, "Future questions a monitor will ask", 28, VIOLET, anchor="middle")
    s.text(48, 444, "Training target", 22, MUTED)
    s.text(48, 497, "maximize I(O; Z | X)", 31, TEAL)
    s.footer("No behavioral labels or monitor feedback; preserve output-relevant information in CoT.")
    s.save()

    s = Slide("oversight", "A propensity is something we can train.", "Ordinary task pressure can already reward evasion.")
    boxes = [(48, "Task reward", ["Complete the", "requested task"]), (440, "Monitor blocks", ["A useful action", "violates a policy"]), (832, "Try to evade", ["Get around the", "monitoring barrier"])]
    for x, head, body in boxes:
        s.box(x, 173, 320, 211, BLUE if x < 832 else PURPLE)
        s.text(x+26, 222, head, 30, NAVY if x < 832 else VIOLET)
        s.text(x+26, 284, body, 27)
    s.arrow(383, 276, 422, 276)
    s.arrow(775, 276, 814, 276)
    s.box(48, 425, 1104, 109, PALE)
    s.text(76, 465, "MAKE MONITORABILITY AN EXPLICIT TRAINING TARGET", 19, TEAL, 600)
    s.text(76, 508, "Reward disclosure and cooperation when they compete with task success.", 27, TEAL)
    s.footer("Test whether the trained propensity survives later training and incentives to conceal.")
    s.save()

    s = Slide("pressure", "The kind of pressure on CoT matters.", "A conflict between outcome reward and CoT reward can favor concealment.")
    s.box(48, 156, 1104, 177, "#FCF2EE")
    s.text(78, 200, "CONFLICTING INCENTIVES", 20, CORAL, 600)
    s.text(78, 255, ["Reward a successful hack", "Penalize mentioning the hack"], 27)
    s.arrow(520, 258, 666, 258)
    s.text(705, 265, "Hack, but hide the intent", 32, CORAL)
    s.box(48, 365, 1104, 177, PALE)
    s.text(78, 409, "INFORMATION OBJECTIVE", 20, TEAL, 600)
    s.text(78, 463, ["Reward CoT–output information", "Constrain output changes"], 27)
    s.arrow(520, 467, 666, 467)
    s.text(705, 474, "Make behavior easier to infer", 29, TEAL)
    s.footer("Information is a different target from looking harmless. Its estimator still needs controls.")
    s.save()

    s = Slide("failure-levels", "Three levels where monitoring can fail.", "Actor training and monitor improvements address different bottlenecks.")
    for x, n, heading, body, fill, color in [
        (48, "1", ["Information", "is present"], ["Did the CoT contain", "the relevant signal?"], PALE, TEAL),
        (440, "2", ["Information", "is extractable"], ["Can the monitor", "read that signal?"], BLUE, NAVY),
        (832, "3", ["Decision", "is correct"], ["Does it apply the", "right monitoring rule?"], BLUE, NAVY)]:
        s.box(x, 156, 320, 293, fill)
        s.text(x+26, 200, n, 25, color)
        s.text(x+26, 255, heading, 33, color)
        s.text(x+26, 371, body, 25)
    s.arrow(383, 303, 422, 303)
    s.arrow(775, 303, 814, 303)
    s.line(48, 480, 368, 480, TEAL, 3)
    s.text(208, 521, "Train the actor", 28, TEAL, anchor="middle")
    s.line(440, 480, 1152, 480, NAVY, 3)
    s.text(796, 521, "Improve the monitor", 28, NAVY, anchor="middle")
    s.footer("Increasing information targets level 1; it does not by itself solve all three levels.")
    s.save()

    s = Slide("agenda", "It is time to train for monitorability.", "Explicitly train disclosure and cooperation with oversight.")
    for x, number, heading, lines, color, fill in [
        (48, "01", ["Known", "properties"], ["Max out disclosure", "of the properties", "we already monitor"], NAVY, BLUE),
        (440, "02", ["General", "information"], ["Develop better", "MI estimators and", "test novel targets"], TEAL, PALE),
        (832, "03", ["Robust", "propensity"], ["Test disclosure under", "later training and", "pressure to conceal"], VIOLET, PURPLE)]:
        s.box(x, 157, 320, 330, fill)
        s.text(x+26, 202, number, 22, color)
        s.text(x+26, 258, heading, 34, color)
        s.text(x+26, 370, lines, 25)
    s.footer("CoT and other forms of monitorability: make the useful propensity a training target.")
    s.save()


def save_plot(fig, name):
    fig.savefig(OUT / f"{name}.png", dpi=100, facecolor="white")
    svg_path = OUT / f"{name}.svg"
    fig.savefig(svg_path, facecolor="white")
    svg_path.write_text("\n".join(line.rstrip() for line in svg_path.read_text().splitlines()) + "\n")
    plt.close(fig)


def charts():
    plt.rcParams.update({"font.family": "Liberation Sans", "font.size": 17,
                         "text.color": INK, "axes.labelcolor": INK,
                         "xtick.color": MUTED, "ytick.color": MUTED,
                         "svg.fonttype": "none", "axes.spines.top": False,
                         "axes.spines.right": False})
    fig = plt.figure(figsize=(12, 6.3))
    fig.text(.04, .90, "Known properties can become more observable.", fontsize=27)
    fig.text(.04, .835, "Spontaneous evaluation-awareness verbalization (%)", fontsize=17, color=MUTED)
    ax = fig.add_axes([.08, .19, .86, .54])
    rows = DATA["verbalization"]["data"]
    for offset, field, color, label in [(-.18, "base", SAGE, "Before"), (.18, "vt", TEAL, "Verbalization training")]:
        bars = ax.bar([i+offset for i in range(3)], [r[field] for r in rows], width=.31, color=color, label=label, zorder=3)
        ax.bar_label(bars, labels=[f"{r[field]:.1f}%" for r in rows], padding=6, fontsize=18, color=INK)
    ax.set_ylim(0, 100)
    ax.set_yticks([0, 25, 50, 75, 100])
    ax.set_xticks(range(3), ["Qwen3.6-35B-A3B", "Inkling", "Kimi K2.6"])
    ax.tick_params(axis="both", length=0, pad=9)
    ax.spines[["left", "bottom"]].set_visible(False)
    ax.grid(axis="y", color=LINE, linewidth=.8, zorder=0)
    ax.legend(loc="upper left", bbox_to_anchor=(0, 1.13), ncols=2, frameon=False, fontsize=16)
    fig.text(.04, .065, "2.4–2.9× more verbalization across three models", fontsize=19, color=TEAL)
    fig.text(.04, .02, "Reported point estimates; uncertainty intervals are not provided in the source table.", fontsize=13, color=MUTED)
    save_plot(fig, "verbalization")

    fig = plt.figure(figsize=(12, 7.2))
    fig.text(.04, .92, "The objective is still Goodhartable.", fontsize=27)
    fig.text(.04, .862, "Answer copying can inflate a CoT–output information score.", fontsize=17, color=MUTED)
    fig.patches.append(FancyBboxPatch((.04, .665), .92, .14, boxstyle="round,pad=0,rounding_size=.015", transform=fig.transFigure, facecolor="#FCF2EE", edgecolor=LINE))
    fig.text(.065, .744, "CoT: … answer B …", fontsize=22, color=CORAL)
    fig.text(.455, .744, "→", fontsize=27, color=MUTED)
    fig.text(.54, .744, "Output: B", fontsize=22, color=CORAL)
    fig.text(.065, .69, "The answer is predictable; the decision process may still be hidden.", fontsize=16, color=MUTED)
    fig.text(.04, .586, "A control: gains remain in CoTs with no detected copies", fontsize=21)
    fig.text(.04, .538, "MBPP · monitor recall among retained reward-hacking trajectories", fontsize=16, color=MUTED)
    ax = fig.add_axes([.24, .205, .69, .255])
    before, after = DATA["mi"]["no_copy_mbpp"]["before"], DATA["mi"]["no_copy_mbpp"]["after"]
    for y, row, color in [(1, before, SAGE), (0, after, TEAL)]:
        ax.barh(y, row["recall"], height=.48, color=color, zorder=3)
        ax.text(row["recall"]+1.2, y, f'{row["recall"]}%  ({row["detected"]}/{row["hacks"]})', fontsize=18, va="center")
    ax.set_xlim(0, 100)
    ax.set_xticks([0, 25, 50, 75, 100], ["0", "25", "50", "75", "100%"])
    ax.set_yticks([1, 0], ["Before", "After MI training"])
    ax.tick_params(axis="both", length=0, pad=10)
    ax.grid(axis="x", color=LINE, linewidth=.8, zorder=0)
    ax.spines[["left", "bottom"]].set_visible(False)
    fig.text(.04, .10, "Evidence against a simple copying explanation; not a guarantee against gaming.", fontsize=18, color=TEAL)
    fig.text(.04, .04, "Separate no-copy cohorts from the headline MBPP result. Counts and point estimates shown.", fontsize=13, color=MUTED)
    save_plot(fig, "goodhart")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    diagrams()
    charts()
    print(f"Rendered {len(list(OUT.glob('*.png')))} PNG/SVG pairs in {OUT}")
