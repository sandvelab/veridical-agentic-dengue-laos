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

**This page is a summary to read in about ten minutes**: the setup in one picture, the case
in brief, and a guided tour of seven stops, each showing an overview and naming one concrete
detail to open. The full description is in [`README-appendix.md`](README-appendix.md).

---

## The setup in one picture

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

## Two kinds of claim, and the three places they live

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

## The case in brief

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

## A guided tour, in seven stops

Each stop shows its **overview** here on the page, enough to see what kind of thing it is
without leaving, and then names **one detail** to open so that you see it at work. Stops 1–5
cover the method; 6 and 7 cover its limits and how the work came about.

### 1. The question, and the shape of the analysis

<a href="AI-generated/claim-tree/README.md"><img src="AI-generated/claim-tree/tree.svg" width="620" alt="The claim tree: 71 nodes, with the main path solid, the paths not taken dashed, and the 17 forks marked"></a>

*Overview:* the whole analysis as a tree. Solid lines are the reported analysis, dashed lines
the paths not taken, and each diamond is a judgment call.
[The claim tree](AI-generated/claim-tree/README.md) is the same thing with every node
clickable.

*Detail:* [`analysis/claim.md`](analysis/claim.md), the root's question claim in two halves
(does the model beat its baselines; how far does that survive the reasonable alternatives)
with the answers below it. Then [`analysis/run.sh`](analysis/run.sh): six lines calling the six
children, then `conclude.py`. Running that file runs the whole analysis.

### 2. The decisions

<a href="AI-generated/claim-tree/decisions.md"><img src="analysis/05_stability/results/fig_fork_sensitivity_both.png" width="520" alt="How far each of the 17 judgment calls moved the reported skill score when switched alone, on the development period and on the held-out year"></a>

*Overview:* the 17 judgment calls, by how far the reported skill score moved when each was
switched alone. Solid bars are the development period, hatched bars the held-out year, and the
vertical lines the reference model's own re-run noise.
[The judgment calls](AI-generated/claim-tree/decisions.md) gives the same as a table: what
each fork decides, which way the reported analysis went and what it did not take.

*Detail, one fork end to end:* how the headline mean over provinces is weighted,
[`analysis/04_score/02_aggregate`](AI-generated/claim-tree/analysis/04_score/02_aggregate/README.md).
Its [`run.sh`](analysis/04_score/02_aggregate/run.sh) calls only `a_unweighted`; the two other
weightings sit beside it, complete. Then open the
[provenance record of `c_caseWeighted`](analysis/04_score/02_aggregate/c_caseWeighted/provenance/aggregate_caseWeighted.md):
the script and its hash, its inputs, its commit, what it found (weighted by cases, the
persistence baseline beats the reported model) and three alternatives considered and
rejected, each with its reason.

*Two more worth a look:* [which model family](AI-generated/claim-tree/analysis/03_models/03_candidate/README.md),
the choice the conclusion is most sensitive to on development, decided by a written
[promotion rule](AI-generated/candidate-forks/family_rule.md); and
[which provinces to include](AI-generated/claim-tree/analysis/02_setup/03_provinces/README.md),
fourth of 17 on development and first on the held-out year.

### 3. One number, and how it was produced

```json
{
 "combo": "main",
 "dataset": "development",
 "our_model": "ensemble",
 "n_locations": 16,
 "n_cells": 371,
 "crps_ours": 18.816872064690028,
 "crps_reference": 22.098446493261456,
 "skill_score": 0.14849796928359138,
 "beats_reference": true,
 "beats_all_baselines": true,
 "paired_mean_diff_vs_reference": -3.281574428571429,
 "paired_se_cluster_split": 1.725702872552236,
 "resolvable_difference_floor": 0.565277280323451
}
```

*Overview:* the reported conclusion as a file,
[`analysis/results/main/conclusion.json`](analysis/results/main/conclusion.json), shown here
as 13 of its 26 fields. Nothing else in the repository states the conclusion;
every report quotes this file.

*Detail:* the script that wrote it, [`analysis/scripts/conclude.py`](analysis/scripts/conclude.py),
and its record, [`analysis/provenance/conclude.md`](analysis/provenance/conclude.md): script
digest, invocation, inputs, environment, seeds, commit and instruction commit. That is Rule 1
in one file.

### 4. The conclusion as a distribution

<a href="AI-generated/claim-tree/analysis/05_stability/README.md"><img src="analysis/05_stability/results/fig_skill_distribution.png" width="480" alt="The skill score of 32 reasonable analyses on the development period, with the reported analysis among them"></a>

*Overview:* the reported analysis (`main`) among the 32 reasonable analyses the
[stability node](AI-generated/claim-tree/analysis/05_stability/README.md) ran. The plotted
values are beside the figure, in
[`fig_skill_distribution.csv`](analysis/05_stability/results/fig_skill_distribution.csv)
(Rule 7).

*Detail:* four result claims, each two sentences:
[C1](AI-generated/claim-tree/claims.md#c1) (the reported score is 13th of 32 reasonable
analyses), [C4](AI-generated/claim-tree/claims.md#c4) (six of 17 judgment calls move the
conclusion further than the reference model moves against itself),
[C7](AI-generated/claim-tree/claims.md#c7) (judgment calls do not add up when combined) and
[C17](AI-generated/claim-tree/claims.md#c17) (ranking analyses on development is a weak guide
to the held-out year).

### 5. A sentence, traced back to the command that grounds it

```mermaid
flowchart LR
  S["A sentence<br/>in the write-up"] --> D["Its row<br/>in the sidecar"] --> C["Result claim<br/>C6"] --> F["Result file<br/>distribution_rows.csv"] --> P["Provenance record<br/>script digest, commit"]
```

*Overview:* every sentence of
[the write-up](Human-AI-collaboration/manuscript/26-09-05_illustratingCase.md) can be followed
down this chain.

*Detail:* one sentence, followed all the way. The write-up says that under one reasonable
weighting a required baseline beats the reported model:

1. the sentence, in [*The stability result*](Human-AI-collaboration/manuscript/26-09-05_illustratingCase.md#the-stability-result-which-is-the-larger-one);
2. its row in the [sidecar](Human-AI-collaboration/manuscript/26-09-05_illustratingCase_sidecar.md#the-stability-result), which names result claim C6;
3. [C6](AI-generated/claim-tree/claims.md#c6) in the claim collection: the statement, its
   scope, its node and who made it (`agent-autonomous`), grounded in
   [`distribution_rows.csv`](analysis/05_stability/results/distribution_rows.csv);
4. the record of the script that wrote that file,
   [`report_distribution.md`](analysis/05_stability/provenance/report_distribution.md), with
   its digest and commit; and below it the per-analysis conclusions, such as
   [`aggregate_caseWeighted/conclusion.json`](analysis/results/aggregate_caseWeighted/conclusion.json),
   produced by the fork you opened at stop 2.

### 6. The checks, and what does not hold

| Scores recomputed from a fresh clone, in a rebuilt environment | Came back identical |
|---|---|
| From the models this project wrote | **207 of 207** |
| From the reference model, an unseeded container | 5 of 345 |

*Overview:* [the clean-room run](AI-generated/validation/26-09-05_cleanroom.md), which rebuilt
the environment from nothing and ran `analysis/run.sh` from a fresh clone. And
[the outsider check](AI-generated/validation/26-09-05_outsider.md), a fresh agent following
the instructions cold.

*Detail:* [*What does not hold*](AI-generated/repro-report/26-09-05_reproducibilityReport.md#5-what-does-not-hold),
the last section of the reproducibility report, and the write-up's own
[*Where this setup was more trouble than it was worth*](Human-AI-collaboration/manuscript/26-09-05_illustratingCase.md#where-this-setup-was-more-trouble-than-it-was-worth).

### 7. How the agent and the human worked

| Who made the decision | Decisions logged, of 247 |
|---|---|
| `agent-autonomous` | 211 |
| `human-set` | 17 |
| `agent-on-human-assessment` | 9 |
| a compound or other label | 10 |

*Overview:* every decision settled while the work ran was logged with who made it, in the
plan's [decision log](Human-input/Plans%20for%20AI%20generation/26-08-22_dengueForecastingCase.md#4b-decisions-settled-during-execution).
The counts are from [how far the plan drifted](AI-generated/plan-drift/26-09-05_planDrift.md)
from the version delivered, measured when the analysis closed on 2026-09-05.

*Detail:* one batch report, [batch 11](AI-generated/batch-reports/26-08-28_b11_ensembleCandidate.md):
the pooled model, the switch of model family onto it, and a prediction registered before the
run that turned out to be wrong and was kept where it was written.

## If something is unclear

The record holds far more detail than any page explains. Clone the repository, start an
agentic AI assistant in the root of the clone, and ask it: to explain a concept, say why a
choice was made, trace a number to the file it came from, or relate two results. The
instructions it reads on starting (`AGENTS.md`, `readme-at-start.md`) orient it to the
project, and it answers by reading the record. Asking questions changes nothing in it.

## The full description

[`README-appendix.md`](README-appendix.md) holds what this page summarises:

- [A. What this repository is for](README-appendix.md#a-what-this-repository-is-for)
- [B. How the analysis is organised: a tree of claims](README-appendix.md#b-how-the-analysis-is-organised-a-tree-of-claims)
- [C. How veridicality is ensured](README-appendix.md#c-how-veridicality-is-ensured)
- [D. How provenance and reproducibility are ensured](README-appendix.md#d-how-provenance-and-reproducibility-are-ensured)
- [E. How the write-up is produced from the claims](README-appendix.md#e-how-the-write-up-is-produced-from-the-claims)
- [F. The record of how the work was done](README-appendix.md#f-the-record-of-how-the-work-was-done)
- [G. What is in the repository](README-appendix.md#g-what-is-in-the-repository)
- [H. Reproducing this analysis](README-appendix.md#h-reproducing-this-analysis)
- [I. Not yet done](README-appendix.md#i-not-yet-done)
- [J. Licence](README-appendix.md#j-licence)

## Where the paper's setup is in this repository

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
