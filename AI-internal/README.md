# AI-internal

The machinery: the scripts the skills call, the reference material the thin skills defer to,
and the log of what has been done.

**Where the scripts are.** The scripts that *compute* the analysis are not here — each lives
in the `scripts/` folder of the node in `analysis/` whose question it answers, and runs under
the pinned `environment/`. The scripts here *maintain and check* the analysis, and run under
`.venv`. The four a reader is most likely to want:

| Script | What it does |
|---|---|
| [`useful-scripts/check_invariants.py`](useful-scripts/check_invariants.py) | The deterministic checks behind `/validate invariants`: the tree's semantics, a provenance record for every result, every digest current, plot data beside every plot, seeds, every claim resolving, and no value crossing steps by hand |
| [`useful-scripts/node.py`](useful-scripts/node.py) | Creates and rewires nodes of the tree, so the parent's `run.sh` always matches its declared relation |
| [`useful-scripts/claims.py`](useful-scripts/claims.py) | Audits the claim collection, and flags draft sentences no claim supports |
| [`useful-scripts/build_claim_tree_md.py`](useful-scripts/build_claim_tree_md.py) | Builds the browsable views in `AI-generated/claim-tree/` (with `build_hierarchical_report.py` for the HTML one) |

Every other script is listed, one row each, in [`useful-scripts/README.md`](useful-scripts/README.md).

## Appendix — what is in this folder

| Path | Holds |
|---|---|
| `useful-scripts/` | The repository's own machinery — the scripts the skills call, and the checks on them. **What is in it is listed in its own `README.md`**, with one row per script; a second list here would go stale the first time a batch adds one |
| `skill-references/` | The exact commands, formats and edge cases the skills defer to |
| `reconnaissance/` | Scripts that establish facts about external systems the project depends on but does not control |
| `vertical-slice/` | The scripts of batch 6. The persistence model itself was **moved into the claim tree by batch 7**, with its history, so it is no longer here |
| `data-acquisition/` | Scripts that bring external data into `Archive/`. One-off: once a file is archived and committed, the repository reproduces without network access |
| `ai_task_history.md` | One line per completed task, `T1`, `T2`, … |
| `ai_task_details.md` | The expanded entry for each |

The task log is **part of the published record** of how the work came about, not a private
working note. Write entries a reader who was not present can follow, and keep them honest
about what did not work.
