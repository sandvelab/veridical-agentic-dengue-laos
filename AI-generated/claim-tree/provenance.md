# Provenance — the Markdown claim tree

The append-only record of each build. Everything else in this folder is generated and is
rebuilt by the command below; this file is not, and is never overwritten.

## The first build — 2026-09-27, row 35

```
result:              AI-generated/claim-tree/   (README.md, claims.md, and one README.md per
                     node under analysis/ -- 71 nodes, 48 claims)
script:              AI-internal/useful-scripts/build_claim_tree_md.py
                     sha256:99453c64bf842df2209da3c58dde6b125924181f88a9b83f6ce8ae240ab034ff
                     imports AI-internal/useful-scripts/build_hierarchical_report.py
                     sha256:769304b52ba8b55e2fe45e4481a9077d07369b0cddf301eb7d56b0cd6f55303f
                     and AI-internal/useful-scripts/claims.py
                     sha256:f9c2951668c503c726ead0dabf626cf1a56875554ea62c3dc78516c7e4330ab3
invocation:          .venv/bin/python AI-internal/useful-scripts/build_claim_tree_md.py
inputs:              analysis/**/claim.md, and Human-AI-collaboration/claims/claims.md
commit:              3d89200
produced:            2026-09-27
node:                not a node -- a view over the tree, like the HTML report
```

A presentation of the tree for reading on GitHub, which renders Markdown and Mermaid but
shows HTML as source. It reads the tree through the HTML builder's own parsing and computes
nothing. Both Mermaid diagrams were rendered with mermaid-cli before committing to confirm
that they parse.

## The rebuild of 2026-12-06 — row 39

```
result:              AI-generated/claim-tree/   (README.md, claims.md, decisions.md, and one
                     README.md per node under analysis/ -- 71 nodes, 48 claims, 17 forks)
script:              AI-internal/useful-scripts/build_claim_tree_md.py
                     sha256:e30f7d374aeee4e9aa6097f183a3d9ff2543c223fd9a86665ac4fd6b1507aeeb
                     imports AI-internal/useful-scripts/build_hierarchical_report.py
                     sha256:769304b52ba8b55e2fe45e4481a9077d07369b0cddf301eb7d56b0cd6f55303f
                     and AI-internal/useful-scripts/claims.py
                     sha256:f9c2951668c503c726ead0dabf626cf1a56875554ea62c3dc78516c7e4330ab3
invocation:          .venv/bin/python AI-internal/useful-scripts/build_claim_tree_md.py
inputs:              analysis/**/claim.md, Human-AI-collaboration/claims/claims.md, and for
                     decisions.md analysis/05_stability/results/fork_sensitivity_both.csv with
                     the two distribution files beside it
commit:              32c83bf, with the builder itself changed in the working tree and not yet
                     committed; every input is as that commit has it
produced:            2026-12-06
node:                not a node -- a view over the tree, like the HTML report
```

What changed in the builder is wording only: the overview, the page of the collection and the
note on how to read a node page now give the two senses of *claim* a name each. A node's
**Claim:** is its *question claim*, the question it sets out to explore; the 48 statements of
the collection are *result claims*, conclusions drawn from results. No page's content moved
otherwise.

The builder gained `decisions.md` and the per-fork line on 2026-11-17, in row 38, and the
folder was rebuilt then without a section being appended here. This section is the first to
record a build that includes that page; the script digest above is of the builder as it
stands after both changes.

The first invocation of this rebuild stopped partway on a file-permission error raised by the
execution sandbox of the session, after the builder had cleared the folder; it was run again
at once to completion, and the folder holds one complete build.

## The rebuild of 2026-12-06 with the tree image — row 40

```
result:              AI-generated/claim-tree/   (README.md, claims.md, decisions.md, tree.svg,
                     and one README.md per node under analysis/ -- 71 nodes, 48 claims,
                     17 forks)
script:              AI-internal/useful-scripts/build_claim_tree_md.py
                     sha256:44065f8792364ff3c776b9ad306288e1053653721e4e7a55440ee9c039529977
                     imports AI-internal/useful-scripts/build_hierarchical_report.py
                     sha256:769304b52ba8b55e2fe45e4481a9077d07369b0cddf301eb7d56b0cd6f55303f
                     and AI-internal/useful-scripts/claims.py
                     sha256:f9c2951668c503c726ead0dabf626cf1a56875554ea62c3dc78516c7e4330ab3
invocation:          .venv/bin/python AI-internal/useful-scripts/build_claim_tree_md.py
inputs:              analysis/**/claim.md, Human-AI-collaboration/claims/claims.md, and for
                     decisions.md analysis/05_stability/results/fork_sensitivity_both.csv with
                     the two distribution files beside it
commit:              2bb1ee6, with the builder's new function in the working tree and not yet
                     committed; every input is as that commit has it
produced:            2026-12-06
node:                not a node -- a view over the tree, like the HTML report
```

The builder gained one output, `tree.svg`: the shape of the whole tree as one small image,
depth left to right and one row per leaf, the main path solid, the paths not taken dashed and
grey, each fork between alternatives drawn as a diamond. It is a diagram of structure and
plots no values; everything drawn is read from the same `claim.md` files the pages are built
from, so there is no data file to keep beside it. It was rendered once with `rsvg-convert`
and looked at before the build. `README.md` embeds it at the first stop of its tour. No other
page's content moved; the stamp on every page names the new date and commit.
