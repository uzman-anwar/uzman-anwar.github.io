# It is time to start training for (CoT) monitorability!

Source: Usman Anwar and Tim B Bakker’s LessWrong draft, post `dHZCRm3BenWJtvhfY`, read 7 December 2026. Private edit links are deliberately excluded from this public directory.

## High-level design

The central claim is that we already depend on models’ propensity to disclose information they could omit. Training that propensity is a neglected research direction. The two papers are evidence for this argument; the thread should not become another summary of the MI paper.

Four movements: the capability-based case is weakening (1–3); disclosure remains valuable (4–5); two approaches and their evidence (6–8); incentives, limitations, and a research agenda (9–14). Each numbered post has one main claim and a visible, independently exportable visual.

## Visual design, before drafting prose

| Post | Claim and role in the argument | Visual |
|---|---|---|
| 01 | It is time to train for monitorability. | Large thesis heading; illustrative internal evaluation awareness → disclosure in CoT. End with the open question of making disclosure reliable even when omission is possible. |
| 02 | The capability-based basis for trust is already weakening. | Two separate evidence panels: Astra’s covert sandbagging and Argon’s undetected sabotage. Different tasks and metrics; no comparative bar chart. |
| 03 | Consequential tasks can require little CoT. | Argon’s LinuxArena side-task completion: 82% without thinking, 85% with thinking. Large point estimates, plus three consequential task examples. |
| 04 | Ability to conceal and default disclosure can coexist. | Two branches from the same model: default transparent reasoning / elicited evasion. This distinction is the conceptual pivot. |
| 05 | Train observability of both known and unknown targets. | Fork: known property → direct verbalization training; unknown future target → preserve information. |
| 06 | Known properties can become more observable. | Three-model paired bars for evaluation-awareness verbalization, common 0–100% axis. Reuse the previous VT tweetprint’s source data. |
| 07 | Unknown targets motivate an information-preserving representation. | CoT between a primary task and future monitoring questions; conditional MI objective. No invented quantitative result. |
| 08 | MI post-training provides proof of concept. | Reuse the approved five-setting overview from the previous tweetprint. Keep the known scope and experimental nature in the text. |
| 09 | Training should reinforce the propensity to cooperate with oversight. | Task pressure → monitor blocks action → retry/evasion; proposed training intervention at the incentive, visibly labeled as a research direction. |
| 10 | The kind of CoT pressure matters. | Conflicting rewards: outcome rewards a hack, CoT penalty rewards hiding its mention. Contrast with information reward linking CoT and output. |
| 11 | The objective is Goodhartable; answer copying is a concrete concern. | Copying shortcut on top; independent no-copy MBPP recall comparison underneath (9/663 vs 223/816). Distinguish measured controls from a guarantee. |
| 12 | Monitoring can fail before the monitor ever gets a useful signal. | Three-stage pipeline: information present → extractable → correct decision. Mark actor training at stage 1 and monitor improvements at 2–3. |
| 13 | Monitorability can improve through revelation or replacement. | Reuse the approved two-route schematic; preserve the open question about behavioral change. |
| 14 | Build a serious training agenda around disclosure. | Three research tracks: known targets, general information, robust propensity. End with the central question. |

## Style and delivery

- Reuse the existing tweetprint’s cream page, serif headings, green accents, numbered cards, left navigation, copy controls, and figure viewer.
- Figures use white backgrounds, Arial-compatible labels, sage for starting policies, teal for trained policies, navy for mechanisms, and restrained violet/coral for distinctions.
- Each slide has a full-width informative heading. No body paragraph rendered into a tiny slide footnote. Experimental setup, denominator, uncertainty, and source belong in the adjacent text/caption.
- Display and enlarge PNGs. Offer PNG copying and downloads for every visual, plus editable SVG exports. No essential visual hidden in a disclosure.
- Copied post text includes its heading and source URLs. The full-thread export derives from the visible page, so there is no separate text draft to go stale.

## Source decisions

- Argon 45.5%: report PDF p.125, Figure 3.27; prompt eliciting maximum evasion, realistic combined CoT/action monitor. This is not an unconditional deployment failure rate.
- Argon 82% vs85%: PDF pp.129–130, Figure 3.31; thinking-on/off policies use separately selected prompts. Display as reported point estimates, not a controlled causal estimate of the effect of removing CoT. The original figure includes Wilson intervals; no interval bounds are invented here.
- Astra: system-card sections 9.2.2.3.1–2. The under-11% WMDP recall is under an explicit evasion instruction.
- Do not reproduce the draft’s comparison of Argon and Opus rates across different evaluations.
- The linked Anthropic incident report supports the malicious PyPI upload, but does not itself support the draft’s claim about new CoT monitors missing it. Omit that example from this thread; Astra and Argon suffice for the argument.
- Goodhart/answer-copying gets a dedicated slide, following the previous tweetprint review. No direct monitor supervision does not imply an ungameable objective. The no-copy result uses separate cohorts from the headline MBPP result.
- The future propensity claim remains a proposed research direction, not an empirically established guarantee of disclosure under adversarial incentives.
