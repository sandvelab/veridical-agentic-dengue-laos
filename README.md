# Autonomously developed dengue forecasting for Laos, veridically

The worked case for *Ten simple rules for reproducible computational research in the age of
agentic AI* — the setup that paper proposes, carried out by an agentic AI system on a real
research problem, and published whole. **The point is the way of working; the forecast is the
illustration.** The problem is forecasting monthly dengue cases across the provinces of Laos
from an existing public dataset, with every model evaluated on an existing open-source
platform for climate-informed disease forecasting ([Chap](https://chap.dhis2.org)) rather than
by a scoring procedure of the project's own. What is shown is a tree of questions and judgment
calls, a provenance chain from every number to the command that produced it, a stability
analysis over the paths not taken, and
[a write-up](Human-AI-collaboration/manuscript/26-09-05_illustratingCase.md) assembled from
recorded claims rather than from memory.

The *veridically* of the title refers to veridical data science (VDS). One of its aims is to
keep an analysis from being over-tuned to one fixed dataset and reported at its most
favourable, a risk that grows when an agent can try many analyses quickly. The setup is built
to that aim, and the case shows what it returns: the model scores ahead of the model it was
set to beat, but **no clear positive conclusion could be reached**, because the margin is
within what the evaluation cannot separate and it does not survive every reasonable
alternative analysis ([the case in brief](#the-case-in-brief)).

The project is finished and this is its public release (2026-09-07).

**The first part of this page is a summary to read in about ten minutes; it ends in a guided
tour of seven stops, each pairing an overview with one concrete detail to open.** The appendix
below it holds the full description, for when you want it.

---

## Executive summary

### The setup in one picture

```mermaid
flowchart LR
  A["Archived data<br/>Archive/"] --> T["Claim tree<br/>analysis/<br/>71 question claims, 17 judgment calls"]
  T -->|"analysis/run.sh<br/>main path only"| R["Reported result<br/>conclusion.json"]
  T -->|"05_stability<br/>paths not taken"| S["32 analyses<br/>a distribution"]
  R --> C["Claim collection<br/>48 result claims"]
  S --> C
  C --> W["Write-up<br/>+ provenance sidecar"]
  V["Checks<br/>invariants · clean-room · outsider"] -.-> T
  V -.-> C
```

Each folder under `analysis/` is a **node**: one question (`claim.md`), the one script that
runs it (`run.sh`), its `scripts/`, its `results/` and a `provenance/` record per result.
Children are either **sub-analyses** (numbered `01_…`, all run) or **alternatives** (lettered
`a_…`, `b_…`, one marked as the main path). Running `analysis/run.sh` follows the main path at
every fork and produces the reported number; the stability node runs the paths not taken, so
the conclusion comes with the distribution around it. What the analysis found is then recorded
as statements, each pointing at the result file behind it, and
[the write-up](Human-AI-collaboration/manuscript/26-09-05_illustratingCase.md) asserts only
what such a statement supports.

### Two kinds of claim, and the three places they live

The word *claim* does double duty in this setup, as it does in the paper it comes from, so this
page gives the two senses a name each:

- A **question claim** is what a node of the analysis sets out to explore. It is a question,
  not an assertion, and it comes *before* the analysis: the node's scripts are run to answer
  it. Every node has exactly one, in its `claim.md` (singular). There are 71.
- A **result claim** is a statement the analysis ended up supporting: a conclusion drawn from
  a result, with a pointer to the result file that grounds it. It comes *after* the analysis.
  There are 48, numbered C1 to C48, in one file, `claims.md` (plural).

The chain therefore runs question claim → scripts → result files → result claim → text. Where
this repository says that text is downstream of claims, which are downstream of results, it
means result claims; question claims sit upstream of the results.

Three things hold them, and their names are close enough to confuse:

| Name | What it is | Where |
|---|---|---|
| **The claim tree** | The analysis itself: the 71 nodes, each a folder with its question claim, its scripts and its results. This is what runs | [`analysis/`](analysis/README.md) |
| **The result claim collection** | The 48 result claims, each naming the result file and the node it rests on. This is what the write-up is written from. Elsewhere it is called the claim collection for short | [`Human-AI-collaboration/claims/claims.md`](Human-AI-collaboration/claims/claims.md) |
| **The browsable view** | A generated, read-only mirror of the other two, made for reading on GitHub: one page per node, the 17 judgment calls on one page, and the claim collection with every link clickable and a map of which node each result claim rests on. Nothing is authored here | [`AI-generated/claim-tree/`](AI-generated/claim-tree/README.md) |

### Where the paper's setup is in this repository

| The paper's element | Here | Open |
|---|---|---|
| A tree of claims, one node per question | `analysis/` — 71 nodes, each a folder holding one question claim | [the claim tree](AI-generated/claim-tree/README.md) |
| A node: claim, main script, scripts, environment override | `claim.md`, `run.sh`, `scripts/`, plus `results/` and `provenance/`; no node needed its own environment | [a node's folder](analysis/04_score/02_aggregate/) |
| Sub-analyses — every child runs | numbered children, called in order | [`analysis/run.sh`](analysis/run.sh) |
| Alternatives — the parent calls only the main path | lettered children; 17 forks, 23 paths not taken | [the judgment calls](AI-generated/claim-tree/decisions.md) |
| The root reproduces the reported result | `analysis/run.sh` → `analysis/results/main/conclusion.json` | [the clean-room run](AI-generated/validation/26-09-05_cleanroom.md) |
| Stability: walk the alternatives, enumerated in advance, within a budget | `analysis/05_stability` — 32 analyses, the manifest committed before any ran | [`manifest.csv`](analysis/05_stability/results/manifest.csv) |
| Rule 1 — provenance for every result | a `provenance/` record per result, naming script digest, inputs, environment, seed, commit | [the headline's record](analysis/provenance/conclude.md) |
| Rule 2 — manual edits as tracked inputs | the `_edited` convention, via `/manual-edit`; no hand edit was made to any output | [`/manual-edit`](.claude/commands/manual-edit.md) |
| Rule 3 — exact versions of external programs | a 174-package lockfile and a Docker image; the reference model by image digest, the data by commit and checksum | [`environment/`](environment/README.md) |
| Rule 4 — version control, instructions included | every provenance record names the code commit *and* the instruction commit | [`AGENTS.md`](AGENTS.md) |
| Rule 5 — intermediates | each node's `results/<combination>/`, as CSV, JSON and NetCDF | [an example](analysis/01_data/02_characterise/results/) |
| Rule 6 — seeds | one project seed, `20260822`, derived per component; determinism measured | [`determinism-checks/`](AI-generated/determinism-checks/README.md) |
| Rule 7 — the data behind every plot | each `fig_*.png` has its `fig_*.csv` beside it | [an example](analysis/05_stability/results/fig_skill_distribution.csv) |
| Rule 8 — hierarchical output | the tree, then national mean → province → month → per-cell score | `AI-generated/hierarchical-report/index.html`, from a clone |
| Rule 9 — text ← claims ← results | the claim collection (the result claims), the write-up, and a sidecar mapping each passage to the result claims it rests on | [result claims](AI-generated/claim-tree/claims.md) · [write-up](Human-AI-collaboration/manuscript/26-09-05_illustratingCase.md) · [sidecar](Human-AI-collaboration/manuscript/26-09-05_illustratingCase_sidecar.md) |
| Rule 10 — public access | this repository, after a secrets and data-permission scan | [`release/`](AI-generated/release/README.md) |
| Validation: invariants, outsider test | 11 deterministic checks; a clean-room rebuild and run; a fresh agent following the instructions | [`validation/`](AI-generated/validation/README.md) |
| Trade-offs stated, not drifted into | tracking level, storage and compute budget fixed in advance | [the settings](readme-at-start.md#at-a-glance) |
| Skills | 17 in `.claude/commands/` — one per rule, five for the machinery, two conveniences | [`.claude/commands/`](.claude/commands/) |
| The closing reproducibility report | what exists, how it is tracked, and what does not hold | [the report](AI-generated/repro-report/26-09-05_reproducibilityReport.md) |

### A guided tour, in seven stops

Each stop starts with an **overview**, enough to see what kind of thing it is, and then names
**one detail** to open so that you see it at work. Stops 1–5 cover the method; 6 and 7
cover its limits and how the work came about.

**1. The question, and the shape of the analysis.**
*Overview:* [the claim tree](AI-generated/claim-tree/README.md) — a diagram of all 71 nodes;
solid arrows are the reported analysis, dashed boxes the paths not taken.
*Detail:* [`analysis/claim.md`](analysis/claim.md), the root's question claim in two halves
(does the model beat its baselines; how far does that survive the reasonable alternatives)
with the answers below it. Then [`analysis/run.sh`](analysis/run.sh): six lines calling the six
children, then `conclude.py`. Running that file runs the whole analysis.

**2. The decisions.**
*Overview:* [the judgment calls](AI-generated/claim-tree/decisions.md) — all 17 forks on one
page: what each decides, which way the reported analysis went, what it did not take, and how
far the conclusion moved when the fork was switched.
*Detail — one fork, end to end:* how the headline mean over provinces is weighted,
[`analysis/04_score/02_aggregate`](AI-generated/claim-tree/analysis/04_score/02_aggregate/README.md).
Its [`run.sh`](analysis/04_score/02_aggregate/run.sh) calls only `a_unweighted`; the two other
weightings sit beside it, complete. Then open the
[provenance record of `c_caseWeighted`](analysis/04_score/02_aggregate/c_caseWeighted/provenance/aggregate_caseWeighted.md):
the script and its hash, its inputs, its commit, what it found — weighted by cases, the
persistence baseline beats the reported model — and three alternatives considered and
rejected, each with its reason.
*Two more worth a look:* [which model family](AI-generated/claim-tree/analysis/03_models/03_candidate/README.md),
the choice the conclusion is most sensitive to on development, decided by a written
[promotion rule](AI-generated/candidate-forks/family_rule.md); and
[which provinces to include](AI-generated/claim-tree/analysis/02_setup/03_provinces/README.md),
fourth of 17 on development and first on the held-out year.

**3. One number, and how it was produced.**
*Overview:* [`analysis/results/main/conclusion.json`](analysis/results/main/conclusion.json) —
the reported conclusion as a file. Nothing else in the repository states it; every report
quotes this file.
*Detail:* the script that wrote it, [`analysis/scripts/conclude.py`](analysis/scripts/conclude.py),
and its record, [`analysis/provenance/conclude.md`](analysis/provenance/conclude.md): script
digest, invocation, inputs, environment, seeds, commit and instruction commit — Rule 1 in one
file.

**4. The conclusion as a distribution.**
*Overview:* the [stability node](AI-generated/claim-tree/analysis/05_stability/README.md) and
its figure, [`fig_skill_distribution.png`](analysis/05_stability/results/fig_skill_distribution.png),
with the plotted values beside it (Rule 7).
*Detail:* four result claims, each two sentences —
[C1](AI-generated/claim-tree/claims.md#c1) (the reported score is 13th of 32 reasonable
analyses), [C4](AI-generated/claim-tree/claims.md#c4) (six of 17 judgment calls move the
conclusion further than the reference model moves against itself),
[C7](AI-generated/claim-tree/claims.md#c7) (judgment calls do not add up when combined) and
[C17](AI-generated/claim-tree/claims.md#c17) (ranking analyses on development is a weak guide
to the held-out year).

**5. A sentence, traced back to the command that grounds it.**
[The write-up](Human-AI-collaboration/manuscript/26-09-05_illustratingCase.md) says that under
one reasonable weighting a required baseline beats the reported model. Follow it down:

1. the sentence, in [*The stability result*](Human-AI-collaboration/manuscript/26-09-05_illustratingCase.md#the-stability-result-which-is-the-larger-one);
2. its row in the [sidecar](Human-AI-collaboration/manuscript/26-09-05_illustratingCase_sidecar.md#the-stability-result), which names result claim C6;
3. [C6](AI-generated/claim-tree/claims.md#c6) in the claim collection — the statement, its
   scope, its node and who made it (`agent-autonomous`), grounded in
   [`distribution_rows.csv`](analysis/05_stability/results/distribution_rows.csv);
4. the record of the script that wrote that file,
   [`report_distribution.md`](analysis/05_stability/provenance/report_distribution.md), with
   its digest and commit; and below it the per-analysis conclusions, such as
   [`aggregate_caseWeighted/conclusion.json`](analysis/results/aggregate_caseWeighted/conclusion.json),
   produced by the fork you opened at stop 2.

**6. The checks, and what does not hold.**
*Overview:* [the clean-room run](AI-generated/validation/26-09-05_cleanroom.md) — the
environment built from nothing and `analysis/run.sh` run from a fresh clone: every score from
a model this project wrote came back identical, 207 of 207, while the reference model, an
unseeded container, did not. And [the outsider check](AI-generated/validation/26-09-05_outsider.md),
a fresh agent following the instructions cold.
*Detail:* [*What does not hold*](AI-generated/repro-report/26-09-05_reproducibilityReport.md#5-what-does-not-hold),
the last section of the reproducibility report, and the write-up's own
[*Where this setup was more trouble than it was worth*](Human-AI-collaboration/manuscript/26-09-05_illustratingCase.md#where-this-setup-was-more-trouble-than-it-was-worth).

**7. How the agent and the human worked.**
*Overview:* the plan's [decision log](Human-input/Plans%20for%20AI%20generation/26-08-22_dengueForecastingCase.md#4b-decisions-settled-during-execution)
— every decision settled while the work ran, each marked `human-set`,
`agent-on-human-assessment` or `agent-autonomous` — and
[how far the plan drifted](AI-generated/plan-drift/README.md) from the version delivered.
*Detail:* one batch report, [batch 11](AI-generated/batch-reports/26-08-28_b11_ensembleCandidate.md):
the pooled model, the switch of model family onto it, and a prediction registered before the
run that turned out to be wrong and was kept where it was written.

### The case in brief

What matters here is less the numbers than their shape: a reported value with the
distribution around it, a held-out check, an external check and a stated noise floor.

**What the case is.** The aim was to develop a spatio-temporal forecasting model for dengue,
using an existing public dataset from Laos (monthly reported cases in each province,
1998–2010, with rainfall, temperature, humidity and population), and to evaluate it on an
existing disease-forecasting platform, [Chap](https://chap.dhis2.org). Chap runs the
cross-validated backtest and computes the score, so the analysis could not define its own
measure of success. The model to beat was one already available for that platform, WHO
EWARS-csd, and the last year of the data, 2010, was set aside before any work began. The full
account is [the case write-up](Human-AI-collaboration/manuscript/26-09-05_illustratingCase.md).

**What it concluded.** A clear positive conclusion could not be reached. The reported model
scores ahead of the reference model and of both required baselines, on the development period
and on the held-out year. But the margin is within what the evaluation cannot separate (1.90
standard errors on development and 0.94 on the held-out year,
[C48](AI-generated/claim-tree/claims.md#c48)), some equally reasonable analyses reverse the
result ([C2](AI-generated/claim-tree/claims.md#c2)), and the advantage is smaller on the year and on the two countries the model was not
developed on. The four points below give the figures.

- **A reported value.** The reported model is a linear opinion pool over two model families of
  our own and the two required baselines, persistence and seasonal climatology. Its skill
  against the reference model (WHO EWARS-csd, at its own defaults), which is the fraction by
  which its mean forecast error (CRPS) is lower than the reference's, is **+0.1485** on the
  development backtest (mean CRPS 18.817
  against 22.098) and **+0.0868** on the held-out year 2010, beating both baselines on each
  ([`conclusion.json`](analysis/results/main/conclusion.json),
  [held out](analysis/results/main__holdout/conclusion.json)).
- **The distribution it belongs to.** Across 32 analyses fixed before any ran, skill spans
  −0.0724 to +0.2320 on development, where the reported one sits 13th, and −0.5038 to +0.2026
  on 2010, where it sits 18th
  ([`distribution.json`](analysis/05_stability/results/distribution.json),
  [held out](analysis/05_stability/results/holdout_distribution.json)). The model family is
  what the conclusion is sensitive to; the choices inside a family mostly are not.
- **An external check.** The development-to-final-year drop replicates on Thailand and Vietnam
  ([`external_vs_laos.json`](analysis/06_external/results/external_vs_laos.json)).
- **Stated limits.** None of it reaches statistical significance and none is claimed. The
  reference model is unseeded, and its own re-run spread is reported beside every comparison
  that divides by it.

### If something is unclear

The record holds far more detail than any page explains. Clone the repository, start an
agentic AI assistant in the root of the clone, and ask it: to explain a concept, say why a
choice was made, trace a number to the file it came from, or relate two results. The
instructions it reads on starting (`AGENTS.md`, `readme-at-start.md`) orient it to the
project, and it answers by reading the record. Asking questions changes nothing in it.

---

## Appendix

- [A. What this repository is for](#a-what-this-repository-is-for)
- [B. How the analysis is organised: a tree of claims](#b-how-the-analysis-is-organised-a-tree-of-claims)
- [C. How veridicality is ensured](#c-how-veridicality-is-ensured)
- [D. How provenance and reproducibility are ensured](#d-how-provenance-and-reproducibility-are-ensured)
- [E. How the write-up is produced from the claims](#e-how-the-write-up-is-produced-from-the-claims)
- [F. The record of how the work was done](#f-the-record-of-how-the-work-was-done)
- [G. What is in the repository](#g-what-is-in-the-repository)
- [H. Reproducing this analysis](#h-reproducing-this-analysis)
- [I. Not yet done](#i-not-yet-done)
- [J. Licence](#j-licence)

### A. What this repository is for

It carries out **one research project**, with full provenance, and writes it up. In general a
repository set up this way produces a very early **first-draft manuscript** from the analysis:
text assembled from the result claims, for the researchers to take further. In this particular
case the write-up is a showcase of that manuscript-text generation:
[*An illustrating case*](Human-AI-collaboration/manuscript/26-09-05_illustratingCase.md),
written as the worked case for a manuscript updating *Ten Simple Rules for Reproducible
Computational Research* (Sandve et al., *PLoS Comput Biol* 2013) for the age of agentic AI,
with a [sidecar](Human-AI-collaboration/manuscript/26-09-05_illustratingCase_sidecar.md)
tracing each of its passages to the result claims it rests on. The project also asks how far
an agentic system gets on a real, representative research problem, and where it fails. The
problem is a forecasting model for dengue in Laos, scored by [Chap](https://chap.dhis2.org),
an existing open-source platform for climate-informed disease forecasting that runs the
evaluation itself. So the repository is itself the object of study: the
dengue model is the task, and **the record of how an agent produced it is the result**. A
model that scores well but whose development cannot be reconstructed would be a failed run.

An agent makes meticulous recording nearly free, but brings three new risks: it can carry a
number in its own context and leave a chain that reads as complete and is broken on disk; it
can search a large space of analyses quickly, which is where a proxy target and the real
objective come apart; and a standing instruction can be dropped silently late in a long
session. The repository's shape answers each of these structurally — the right thing is the
easy thing, and the wrong thing is detectable. [`MOTIVATION.md`](MOTIVATION.md) gives the
full argument.

### B. How the analysis is organised: a tree of claims

Each folder under [`analysis/`](analysis/README.md) is a node that states one **question
claim**, an analytical aim, in its `claim.md`, alongside the scripts, results and provenance
that answer it. The root node is the project's question, and each child narrows it. A node's `claim.md`
declares which of two relations its children stand in:

- **Sub-analyses** (numbered `01_…`, `02_…`): the children are the parts of one approach
  (prepare the data, build the models, score them), and all of them run, in order. Together
  they answer the parent.
- **Alternatives** (lettered `a_…`, `b_…`): the children are competing, equally defensible
  answers to one judgment call, such as which provinces to include, which model family to
  use, or how to weight the pool. Exactly one is marked as the main path, and that is what
  the reported analysis runs. The others stay in the tree, complete and runnable.

This one structure serves both aims of the project. For **reproducibility**, following the
main path at every alternatives node gives a single executable chain from raw data to the
reported number (`analysis/run.sh`), and every result on it carries its provenance. For
**veridicality**, the alternatives nodes are an explicit, machine-readable list of the
project's judgment calls. The stability node reads them from the tree and re-runs the
conclusion with each one switched. That turns "would an equally reasonable analyst have
reached the same conclusion?" into a computed distribution rather than an assertion. What
each node found is recorded as result claims tied to the result files behind them, and the
write-up is assembled from those.

The same code path serves the reported analysis and every alternative: each node below
`01_data` reads and writes under `results/$COMBO/`, where `COMBO` names one combination of
choices and defaults to `main`. [`analysis/README.md`](analysis/README.md) explains the
mechanism and describes every node.

### C. How veridicality is ensured

Reproducibility says what was done; veridicality asks whether the conclusion would survive a
differently-but-equally-reasonably conducted analysis. One aim of veridical data science
(VDS) is to avoid over-tuning to a given, static dataset and the over-optimistic conclusion
that comes of it. The measures below are how this setup pursues that aim, and in this case
what they returned is that a clear positive conclusion could not be reached
([the case in brief](#the-case-in-brief)).

- **The analysis is a tree of questions, not a pipeline of steps** (see B): 71 nodes, 17
  forks, 23 paths not taken, and `analysis/run.sh` still reproduces exactly the reported
  analysis.
- **The stability analysis is part of the tree.** `05_stability` runs every fork taken alone
  and eight pairs chosen by a rule fixed in advance — 32 analyses — and reports the
  conclusion as the distribution over them, with each fork's effect measured against the
  reference model's own re-run noise.
- **The final year was cut off before any work began and opened once.** 2010 was never read
  during development; the set of analyses run on it was frozen and committed first, and the
  driver refuses to re-run a held-out row.
- **An external check** re-runs the reported model, unchanged, on two countries it never saw.
- **Every judgment call is recorded with its agency** — `human-set`,
  `agent-on-human-assessment` or `agent-autonomous` — in the plan's decision log and the
  nodes' `claim.md`. How far the plan drifted during execution, and who drove each change, is
  a reported result in [`AI-generated/plan-drift/`](AI-generated/plan-drift/README.md).
- **Failures are kept**: models that lost, approaches abandoned and defects found stay in the
  record with what went wrong.

### D. How provenance and reproducibility are ensured

- **No number reaches a result claim except through a file.** Every reported figure is read
  by a script from the files Chap wrote, never from terminal output, and every result carries
  a `provenance/` record naming the script, its digest, the inputs and the commit.
- **Text is downstream of result claims, which are downstream of results** (see E).
- **The environment is pinned at three layers**: a declarative specification, an exact lock
  of 174 packages (CPython 3.13.0, `chap-core` 2.1.0), and a Docker image. The reference
  model is pinned by image digest, the data by source-repository commit and checksum.
- **Every stochastic step is seeded** from one project seed.
- **Verification instead of trust.** `/validate` runs eleven invariant checks on the record;
  a **clean-room** run rebuilt the environment from nothing and ran `analysis/run.sh` from a
  fresh checkout — every score from a model this project wrote came back identical, 207 of
  207 ([`26-09-05_cleanroom.md`](AI-generated/validation/26-09-05_cleanroom.md)); and an
  **outsider** check had a fresh agent follow the instructions cold
  ([`26-09-05_outsider.md`](AI-generated/validation/26-09-05_outsider.md)).
- **The instructions are part of the method** and are published with it: `AGENTS.md` and the
  skills in `.claude/commands/` determine how the analysis was produced.

The qualification travels with the claim: our models reproduce bit for bit, **the reference
model does not** — it is an unseeded container, so every figure dividing by it is a draw,
and the reports say which ones moved.

### E. How the write-up is produced from the claims

Writing is two steps, kept apart on purpose. First, each finding is recorded as a **result
claim** in the [claim collection](Human-AI-collaboration/claims/claims.md): a statement of one or
two sentences, with the result file that grounds it, the node that produced it, the scope
within which it holds, the alternatives that bear on it, and who made the call
(`human-set`, `agent-on-human-assessment` or `agent-autonomous`). What the stability
analysis showed is recorded as claims like any other. Second, the
[write-up](Human-AI-collaboration/manuscript/26-09-05_illustratingCase.md) is written from
the collection and from nothing else: a passage may assert only what a claim supports. A
[provenance sidecar](Human-AI-collaboration/manuscript/26-09-05_illustratingCase_sidecar.md)
beside it maps every passage to the claims it rests on. Where a passage rests on no claim,
the sidecar says instead whether it describes the design, describes the project's own
record, or is a labelled judgment. Any sentence can therefore be followed to a command:
sentence → claim → result file → provenance record → commit. `/validate` checks that every
claim points at a result that exists. Keeping the steps apart stops a fluent sentence from
running ahead of its number. That is the failure an agent writing from its own context is
most prone to.

The claim collection is [`Human-AI-collaboration/claims/claims.md`](Human-AI-collaboration/claims/claims.md);
the copy under `AI-generated/claim-tree/` is the same collection with its links made
clickable and a map of which node each claim rests on.

### F. The record of how the work was done

The agent worked from a plan written by the human, executed one **batch** per session.

| To see | Open |
|---|---|
| The plan: aim, success criterion, non-negotiables, decisions fixed in advance | [`26-08-22_dengueForecastingCase.md`](Human-input/Plans%20for%20AI%20generation/26-08-22_dengueForecastingCase.md) §1–4 |
| Every decision settled during the work, with its agency | the same plan, [§4b](Human-input/Plans%20for%20AI%20generation/26-08-22_dengueForecastingCase.md#4b-decisions-settled-during-execution) |
| The batch ledger: one row per batch, its aim, its status, its report | the same plan, [§6](Human-input/Plans%20for%20AI%20generation/26-08-22_dengueForecastingCase.md#6-batch-ledger) |
| What each batch established, one paragraph each | [`AI-generated/batch-reports/`](AI-generated/batch-reports/README.md) |
| The plan as delivered, before any of it ran | [`Archive/plan-as-delivered/`](Archive/plan-as-delivered/) |
| How far the plan moved, measured | [`AI-generated/plan-drift/`](AI-generated/plan-drift/README.md) |
| A counterfactual run outside the tree: the promotion rule iterated to a fixpoint | the branch `greedy`, never merged |
| The task log | [`AI-internal/ai_task_history.md`](AI-internal/ai_task_history.md) |
| The project's full state, every setting and every reported figure | [`readme-at-start.md`](readme-at-start.md) |

### G. What is in the repository

| Path | Holds |
|---|---|
| [`analysis/`](analysis/README.md) | The claim tree. `analysis/run.sh` reproduces the whole reported analysis, the distribution around it and the external check. **Every script that computes a reported result is in a node's `scripts/` here.** |
| `environment/` | The one main environment; nodes override only where they must. |
| [`Human-AI-collaboration/`](Human-AI-collaboration/README.md) | The claim collection (the 48 result claims), and the [write-up](Human-AI-collaboration/manuscript/26-09-05_illustratingCase.md) written from it with its provenance sidecar. |
| `Archive/` | Imported source material — the data, the source manuscript, the plan as delivered — never edited, marked `(IS_SHADOW)`. |
| [`AI-generated/`](AI-generated/README.md) | Derived documents: the claim-tree and hierarchical views, the reproducibility and release reports, validation runs, plan drift, one report per executed batch. |
| [`AI-internal/`](AI-internal/README.md) | The machinery: the scripts the skills call (the invariant checker, the tree builder, the report builders), skill references, the task log. |
| [`Human-input/`](Human-input/README.md) | The plan the agent executed, one batch per invocation, with its ledger and decision log. |
| `AGENTS.md`, `.claude/commands/` | The standing instructions and the skills — the method. |
| [`readme-at-start.md`](readme-at-start.md), [`MOTIVATION.md`](MOTIVATION.md) | What this project is, in full; why the repository has this shape. |

### H. Reproducing this analysis

Two environments, and they are not interchangeable. `environment/chapenv/` runs the
analysis; `.venv/` runs the repository's own machinery. Neither is tracked, and both are
built from a specification that is.

```bash
# 1. the analysis environment — CPython 3.13.0 and chap-core 2.1.0, installed from
#    environment/lock.txt (174 packages, exact versions). Needs `uv` on PATH.
bash environment/install-chap.sh

# 2. run everything
bash analysis/run.sh

# 3. check the record is complete
python3 -m venv .venv          # the machinery interpreter, stdlib only
.venv/bin/python AI-internal/useful-scripts/check_invariants.py
```

`environment/environment.yml` is the **declarative** half — what was asked for — and is not
a conda file; `environment/lock.txt` is what actually reproduces, and `install-chap.sh`
installs from it and reports any difference between what it built and what that file says.
`environment/Dockerfile` freezes the same package set into an image.

**`analysis/run.sh` takes many hours from cold** — the clean-room run of 2026-09-05 took
14.9 — because it reproduces the reported result, the 32 analyses around it on the
development period and again on the held-out year, and the external check. Most of that time
is the reference model: an external container, unseeded, re-run four times per dataset
through an emulated amd64 image. **Docker must be running**; without it everything except
the reference model and the comparisons that divide by it will still run.

`/hierarchical-report` rebuilds the claim-tree and HTML views from the tree in a few seconds.

### I. Not yet done

A **citable, versioned snapshot with a persistent identifier** (e.g. a Zenodo DOI) — the one
step of the release that needs an account the agent does not have. Until it exists, cite
this repository and the commit you used.

### J. Licence

Two licences, because this repository is both a record and a program.

- **`LICENSE` — CC BY 4.0** covers the documents, data, records and prose: the root-level
  documents, `AI-generated/`, `Human-AI-collaboration/`, `Human-input/`, `Archive/`, and
  under `analysis/` every `claim.md`, every `provenance/` record and every `results/` file.
- **`LICENSE-CODE` — MIT** covers the scripts: `analysis/**/scripts/`, every `run.sh`,
  `AI-internal/useful-scripts/`, `.claude/` and `environment/`.

Material under `Archive/` also carries the terms it came with, stated per directory in each
`provenance.md`; where an upstream licence applies, it governs and nothing here narrows it.
Third-party code built into the Chap model contract directories carries its own licence.

Use either half and cite the work; both permit commercial use.
