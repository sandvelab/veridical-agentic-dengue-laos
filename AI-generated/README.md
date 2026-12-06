# AI-generated

Documents derived from the analysis and from the record of how it was done — views of the
tree, reports on it, and checks of it. None of it is the analysis itself, which is in
`analysis/`. **Never hand-edit anything here**: if a derived document is wrong, its source is
wrong.

## For a reader — where to start

| To see | Open |
|---|---|
| The tree, browsable on GitHub: one page per node, its question claim and then what it found | [`claim-tree/`](claim-tree/README.md) |
| The 17 judgment calls on one page, and how far each moved the conclusion | [`claim-tree/decisions.md`](claim-tree/decisions.md) |
| Every result claim (each statement the analysis supports), linked to its node and the result behind it | [`claim-tree/claims.md`](claim-tree/claims.md) |
| What exists, how it is tracked, and — in §5 — what does not hold | [`repro-report/`](repro-report/26-09-05_reproducibilityReport.md) |
| Whether the method did what it claims: clean-room runs, the outsider check | [`validation/`](validation/README.md) |
| What each batch of work established, a paragraph each | [`batch-reports/`](batch-reports/README.md) |
| How far the plan moved while it ran, and who moved it | [`plan-drift/`](plan-drift/README.md) |
| A reported number descended to the per-cell scores it averages | `hierarchical-report/index.html`, opened from a clone |

---

## Appendix

### A. How each folder is produced

Most of what is here is produced by a recorded recipe and can be rebuilt, so it can also be
deleted without loss — and should be, when its source goes away.

| Path | Produced by | Rebuild with | Regenerable |
|---|---|---|---|
| `claim-tree/` | `build_claim_tree_md.py` from `analysis/` and the claim collection | `/hierarchical-report` | yes, seconds |
| `hierarchical-report/` | `build_hierarchical_report.py` from `analysis/` | `/hierarchical-report` | yes, seconds |
| `repro-report/` | `repro_inventory.py` over the tree, the claims and the provenance, with the narrative written from it | `/repro-report` | inventory yes; the narrative is written and dated |
| `release/` | `release_scan.py` and `release_manifest.py` over the tree and the git history | `/release` | yes, and the scan's history half takes minutes |
| `batch-reports/` | `/do`, one per executed batch of the plan | — | **no** |
| `chap-reconnaissance/` | `AI-internal/reconnaissance/` against the pinned `chap-core` | re-run the script | yes |
| `method-reconnaissance/` | `AI-internal/reconnaissance/` against the pinned reference model and the model library | re-run the scripts | recipe yes, numbers **no** |
| `vertical-slice/` | `AI-internal/vertical-slice/` against the development file | — | superseded: the tree reproduces it |
| `validation/` | `/validate cleanroom` and `/validate outsider`, and targeted checks written for one defect | re-run the check | recipe yes, findings **no** |
| `determinism-checks/` | `AI-internal/useful-scripts/verify_model_determinism.sh` | re-run the script | yes, ~3 min |
| `candidate-forks/` | `AI-internal/useful-scripts/candidate_fork_sweep.py` and `family_leaderboard.py` against the tree | re-run the sweep, or rebuild the table | every round but the first yes; **round 1 no** |
| `plan-drift/` | `AI-internal/useful-scripts/plan_drift.py` against the delivered and live plans | re-run the script | yes, seconds |

**`batch-reports/` is the exception and should not be pruned with the rest.** Each report is
an account of what happened during one batch — what was established, what went wrong, what
was decided and by whom. Re-running a batch produces a *different* report rather than the
same one, so there is no recipe that rebuilds these. They sit here because `/do` generates
them, not because they are disposable.

### B. What each folder holds

- `claim-tree/` — the tree as linked Markdown, for reading on the repository host, which
  renders Markdown and Mermaid but shows HTML as source: an overview with a diagram of every
  node, one page per node laid out as **Claim:** and **Result:** with links into the node's
  real files (the **Claim:** there is the node's question claim), the claim collection with a
  map of which node each result claim rests on, and the
  judgment calls with each fork's effect on the conclusion as `05_stability` recorded it,
  and `tree.svg`, the tree's shape as one small image, which the root `README.md` embeds. A
  dated snapshot, committed, stamped with the commit it was built from.
- `hierarchical-report/` — the linked drill-down over the claim tree (Rule 8). The tree
  supplies the upper levels; below them are four more, one page per scored combination: the
  national mean each model is reported at, that mean by province, each province by month,
  and the per-cell scores every mean above is an average of. Every number on it is displayed
  from the file the analysis wrote rather than recomputed. A dated snapshot, committed; its
  `README.md` states the build and the page count, and its `provenance.md` records each build.
- `repro-report/` — the closing report (Rule 10): what was produced, what is tracked and how,
  the veridical section, the agency record, and what does not hold. Its §5 is the section to
  read first and is longer than its §1. Every count comes from `repro_inventory.json` beside
  it rather than from prose, because a closing report that quotes a figure nobody can
  recompute is the failure the report itself is about.
- `release/` — Rule 10's safety scan and assembly as files: credentials in the working tree
  and in every blob the history holds, what each archived dataset says about its own licence,
  and every item Rule 10 names checked against what git tracks. **The release is the
  repository**, so assembly is a verification and not a copy.
- `validation/` — what the checks on the method found, one file per run: `/validate
  cleanroom` and `/validate outsider`, and checks written for one defect each — such as the
  frozen phase-E set put to eleven situations to see whether it defends itself. Each reports
  its differences rather than announcing success.
- `determinism-checks/` — Rule 6 verified by running each of our models twice and diffing.
- `batch-reports/` — one report per executed batch, and **what each one established is
  listed in that folder's own `README.md`**, a paragraph per batch. Batch 21's report is on
  the branch `greedy` and is deliberately not copied here.
- `plan-drift/` — how far the live plan has moved from the plan as delivered, measured
  rather than described: section-by-section survival, the ledger's growth, the decision log
  tallied by agency, and the plan's commit history. A reported result, because it is the
  project's only direct evidence on how far an agentic system can be handed a research plan
  and left to run it. Regenerable; the figures are a function of the commit it is run at.
- `candidate-forks/` — what every alternative to a candidate's configuration scores on the
  development data, what each candidate *family* scores at its own main path, and the two
  rules by which forks and families are promoted (`promotion_rule.md`, `family_rule.md`).
  Every number is copied from a file inside the tree. **Round 1's table is not regenerable**
  — the tree's results behind it were replaced by round 2 — and it is the record candidate 1's
  promotion was decided from; `boosted_round1/`, `ensemble_round1/` and `families/` are
  regenerable. This is a phase-C selection aid; the stability result lives in the tree, at
  `analysis/05_stability/`. The manifest also reads each fork child's measured effect from
  these tables as the prior that **orders** its rows, and only from a sweep whose recorded
  base configuration still matches the family's current one.
- `chap-reconnaissance/` — what the installed Chap platform is and does, captured in batch 2.
  None of its numbers is a result of this project.
- `method-reconnaissance/` — what the reference model scores, costs and varies by on this
  dataset, and what else Chap's model library holds, captured in batch 4. The *recipe* is
  regenerable; the numbers are not, because the reference model is unseeded, so its
  evaluation `.nc` is kept. None of its numbers is a result of this project — the reported
  reference score comes from a node in the tree.
- `vertical-slice/` — what the first model of our own scored, end to end, on the real
  development file, captured in batch 6. **None of its numbers is a reported result**, and it
  is **superseded**: batch 7 moved the model into
  `analysis/03_models/01_baselines/01_persistence/a_empiricalChange/` and reproduced its mean
  CRPS from there to the last digit. Kept as the record of the batch that exercised the chain
  before there was a tree to run it in; `run_vertical_slice.sh` points at a directory that has
  since moved, and batch 6 is reproducible from the commit its provenance records name.
