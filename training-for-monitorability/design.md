# It is time to start training for (CoT) monitorability!

Source: Usman Anwar and Tim B Bakker’s LessWrong draft, post `dHZCRm3BenWJtvhfY`, read 7 December 2026. Private edit links are deliberately excluded from this public directory.

## High-level design

The author's revised opening in the Google Doc sets the argument: CoT monitorability is already in a bad state; the capability-based case is fraying; most practical value comes from models' propensity to “yap”; this makes monitorability targetable through training. Preserve that opening. The broader thesis includes CoT and other forms of monitorability; the two research examples specifically concern CoT.

Posts 2–3 establish the current problem and the two weakened capability assumptions. Post 4 explains why monitoring still has value. Post 5 draws the training conclusion before introducing methods. Posts 6–9 show how to act on it, with two proofs of concept. Posts 10–13 address the concrete questions about training, Goodharting, information, and behavior. Post 14 returns to the opening thesis and specifies the work it calls for.

## Visual design, before drafting prose

| Post | Claim and role in the argument | Visual |
|---|---|---|
| 01 | It is about time to train CoT and other forms of monitorability. | Thesis and three linked panels: capability-based trust is fraying → useful disclosure remains → train that propensity. |
| 02 | Monitor evasion is already here. | Two separate evidence panels: Astra's covert sandbagging and Argon's undetected sabotage. Different tasks and metrics; no comparative bar chart. |
| 03 | Consequential tasks can require little CoT. | Argon's LinuxArena completion: 82% without thinking, 85% with thinking. Two consequential task examples. |
| 04 | Most practical value comes from propensity to yap. | The same capable model discloses by default but can omit information when evasion is elicited. Useful disclosure need not be computationally necessary. |
| 05 | A propensity is something we can train. | Task pressure → monitor blocks action → evasion; explicit training for disclosure and cooperation targets this incentive. |
| 06 | Train observability of known and unknown targets. | Known property → direct verbalization training; unknown future target → preserve information. |
| 07 | Direct training for disclosure already works. | Three-model paired bars for evaluation-awareness verbalization, common 0–100% axis. |
| 08 | Unknown targets motivate retaining information. | CoT between a primary task and future monitoring questions; conditional MI objective. |
| 09 | General training for monitorability works too. | Approved five-setting MI overview. The result is evidence for the thesis, not a second paper summary. |
| 10 | The kind of CoT pressure matters. | Conflicting outcome/CoT rewards favor concealment; information reward links CoT and output. |
| 11 | The objective is Goodhartable; answer copying is a concrete concern. | Copying shortcut; no-copy MBPP recall comparison (9/663 vs 223/816). |
| 12 | Stronger monitors cannot recover absent information. | Information present → extractable → correct decision. Actor training targets stage 1. |
| 13 | Preserve the behavior being reported as far as possible. | Approved revelation/replacement schematic. |
| 14 | Act on the opening thesis. | Explicit training for disclosure and cooperation: known properties, general information, robust propensity. |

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
