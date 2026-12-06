#!/usr/bin/env python3
"""Generate a Markdown mirror of the claim tree, for browsing on the repository host.

The HTML report (`build_hierarchical_report.py`) needs a browser and a checkout; a
repository host renders Markdown and Mermaid natively, with relative links between
files. So this writes, under `AI-generated/claim-tree/`:

- `README.md` — the overview: the reported conclusion, a Mermaid diagram of the whole
  tree (main path solid, paths not taken dashed), and a linked indented list of every
  node, because the host's Mermaid does not follow links.
- `analysis/**/README.md` — one page per node, laid out as **Claim:** and **Result:**,
  then the claims from the collection that rest on it, its children, and links into
  the node's real `results/`, `scripts/`, `provenance/` and `run.sh`. A folder's
  README is what the host shows when the folder is opened, so the tree is browsed by
  clicking down through folders.
- `claims.md` — the claim collection, each claim linked to its node and its grounds,
  with a Mermaid map of which node each claim rests on and which claims cite others.
- `decisions.md` — the judgment calls: one row per alternatives node, giving its
  question, the main path, the paths not taken, and how far switching it alone moved
  the reported conclusion on each dataset, as `05_stability` recorded it. The same
  figures appear on each fork's own page.

Presentation only: it reads `claim.md` files and the claim collection through the
HTML builder's own parsing, so the two views cannot disagree about what a node says,
and it computes nothing — the fork effects are displayed from
`analysis/05_stability/results/fork_sensitivity_both.csv` and the noise bands from the
two `distribution` files, as written. Generated — never hand-edit the output.

Dual interface:
    API:  build_tree_md(root=".", out="AI-generated/claim-tree") -> Path
    CLI:  python build_claim_tree_md.py [--root .] [--out DIR]
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_hierarchical_report as report  # noqa: E402  — the tree's parsing, shared
import claims as claim_collection  # noqa: E402

REGENERATE = ".venv/bin/python AI-internal/useful-scripts/build_claim_tree_md.py"
KEEP = {"provenance.md"}  # written by hand, appended to, never regenerated


def _commit(root: Path) -> str:
    try:
        return subprocess.run(["git", "-C", str(root), "rev-parse", "--short", "HEAD"],
                              capture_output=True, text=True).stdout.strip() or "not committed"
    except FileNotFoundError:
        return "git unavailable"


def _one_line(text: str, limit: int = 170) -> str:
    line = " ".join(text.split())
    return line if len(line) <= limit else line[:limit].rsplit(" ", 1)[0] + " …"


def _demote(text: str) -> str:
    """Headings inside an answer become level four, so they nest under the page's own."""
    return re.sub(r"^#{1,3} ", "#### ", text, flags=re.M)


def _link_claim_ids(text: str, to_claims: str) -> str:
    return re.sub(r"\bC(\d+)\b", lambda m: f"[C{m.group(1)}]({to_claims}#c{m.group(1)})", text)


def _grounds(c: dict, to_repo_root: str) -> str:
    out = []
    for t in c.get("grounds", "").split("·"):
        t = t.strip().strip("`")
        if t:
            out.append(f"[`{Path(t).name}`]({to_repo_root}{t})")
    return " · ".join(out)


class Tree:
    """The claim tree, read once: each node's info, whether it is on a path not taken."""

    def __init__(self, root: Path):
        self.root = root
        self.info: dict[str, dict] = {}
        self.not_taken: set[str] = set()
        self.order: list[str] = []
        self._walk(root / "analysis", inherited=False)

    def _walk(self, node: Path, inherited: bool) -> None:
        rel = node.relative_to(self.root).as_posix()
        info = report._read(node)
        self.info[rel] = info
        self.order.append(rel)
        if inherited:
            self.not_taken.add(rel)
        for c in info["children"]:
            off = info["kind"] == "alternatives" and c.name != info["main_path"]
            self._walk(c, inherited or off)

    def children(self, rel: str) -> list[str]:
        return [c.relative_to(self.root).as_posix() for c in self.info[rel]["children"]]


STABILITY = "analysis/05_stability/results"
FORK_EFFECTS = f"{STABILITY}/fork_sensitivity_both.csv"
KIND_LABEL = {  # the stability manifest's `kind` column, in words
    "setup": "the data every model faces",
    "baseline": "how a required baseline is built",
    "family": "which model family is ours",
    "candidate": "inside one of our model families",
    "scoring": "how the answer is scored",
}


class Effects:
    """How far each fork moved the conclusion, as `05_stability` wrote it. Read, not computed."""

    def __init__(self, root: Path):
        self.rows: dict[str, dict] = {}
        self.band: dict[str, float | None] = {"development": None, "holdout": None}
        p = root / FORK_EFFECTS
        if p.is_file():
            with p.open(newline="") as f:
                self.rows = {r["fork"]: r for r in csv.DictReader(f)}
        for ds, name in (("development", "distribution.json"),
                         ("holdout", "holdout_distribution.json")):
            q = root / STABILITY / name
            if q.is_file():
                self.band[ds] = json.loads(q.read_text()).get(
                    "reference_noise_band", {}).get("skill_band")

    def get(self, fork: str) -> dict | None:
        return self.rows.get(fork)

    @staticmethod
    def move(row: dict, ds: str) -> str:
        """The largest move in skill on one dataset, bold when it clears that dataset's band."""
        v = row.get(f"{ds}_largest_abs_delta_skill", "")
        if v == "":
            return "—"
        text = f"{float(v):.4f}"
        return f"**{text}**" if row.get(f"{ds}_moves_more_than_noise") == "True" else text


def _stamp(today: str, commit: str) -> str:
    return (f"> **A snapshot, generated {today} from the tree at commit `{commit}`.** "
            f"Everything here is derived from files the repository versions and regenerates "
            f"in seconds with `{REGENERATE}` (or `/hierarchical-report`). If the tree has "
            f"changed since that commit, rebuild rather than trust this copy; never hand-edit.")


def _node_page(tree: Tree, rel: str, out: Path, by_node: dict[str, list[dict]],
               stamp: str, effects: Effects) -> None:
    info = tree.info[rel]
    depth = len(Path(rel).parts)
    to_mirror = "../" * depth
    to_repo = "../" * (depth + 2)
    to_claims = to_mirror + "claims.md"
    parts_ = Path(rel).parts

    trail = [f"[overview]({to_mirror}README.md)"]
    for i, name in enumerate(parts_[:-1]):
        trail.append(f"[{name}]({'../' * (len(parts_) - 1 - i)}README.md)")
    lines = [" / ".join(trail) + f" / **{parts_[-1]}**", "", f"# {parts_[-1]}", ""]
    if rel in tree.not_taken:
        lines += ["*On a path not taken — an alternative the reported analysis did not use. "
                  "It is complete and runnable, and the stability analysis ran it.*", ""]

    lines += [f"**Claim:** {info['claim']}", ""]
    answer = report.answers_text(info["answers"])
    lines += ["**Result:**", "", _demote(answer) if answer else "*No result recorded.*", ""]

    mine = by_node.get(rel, [])
    if mine:
        lines += ["## Claims resting on this node", ""]
        for c in mine:
            lines.append(f"- **[{c['id']}]({to_claims}#{c['id'].lower()})** — "
                         f"{_link_claim_ids(c['statement'], to_claims)}")
        lines.append("")

    kids = tree.children(rel)
    if kids:
        kind = info["kind"] or "?"
        head = "Alternatives" if kind == "alternatives" else "Sub-analyses"
        lines += [f"## {head}", ""]
        if kind == "alternatives":
            lines += ["Competing ways of answering this node's claim. The reported analysis "
                      "takes the **main path**; the others are run by `05_stability`.", ""]
        for k in kids:
            name = Path(k).name
            tag = ""
            if kind == "alternatives":
                tag = " — **main path**" if name == info["main_path"] else " — *not taken*"
            n = len(by_node.get(k, []))
            ntag = f" · {n} claim{'s' * (n != 1)}" if n else ""
            lines.append(f"- [{name}]({name}/README.md){tag}{ntag}  ")
            lines.append(f"  {_one_line(tree.info[k]['claim'])}")
        lines.append("")
        eff = effects.get(rel) if kind == "alternatives" else None
        if eff:
            lines += [
                "**How much this choice matters.** Taking a path not taken here instead of the "
                "main path, with every other choice left alone, moved the reported skill score "
                f"by at most {Effects.move(eff, 'development')} on the development backtest and "
                f"{Effects.move(eff, 'holdout')} on the held-out year — rank "
                f"{int(float(eff['development_sensitivity_rank']))} and "
                f"{int(float(eff['holdout_sensitivity_rank']))} of {len(effects.rows)} judgment "
                "calls. Bold means larger than the reference model's own re-run spread on that "
                f"dataset. All {len(effects.rows)} side by side: [the judgment calls]"
                f"({to_mirror}decisions.md); source: [`{Path(FORK_EFFECTS).name}`]"
                f"({to_repo}{FORK_EFFECTS}).", ""]

    node = tree.root / rel
    material = [f"[`claim.md`]({to_repo}{rel}/claim.md)"]
    for sub in ("results", "scripts", "provenance"):
        if report._files(node / sub, tree.root):
            material.append(f"[`{sub}/`]({to_repo}{rel}/{sub})")
    if (node / "results" / "main").is_dir():
        material.append(f"[`results/main/`]({to_repo}{rel}/results/main)")
    if (node / "run.sh").exists():
        material.append(f"[`run.sh`]({to_repo}{rel}/run.sh)")
    lines += ["## Material", "", "The node's own files: " + " · ".join(material) + ".", "",
              "---", "", stamp, ""]

    page = out / rel / "README.md"
    page.parent.mkdir(parents=True, exist_ok=True)
    page.write_text("\n".join(lines))


def _headline(root: Path) -> list[str]:
    p = root / "analysis" / "results" / "main" / "conclusion.json"
    if not p.is_file():
        return []
    c = json.loads(p.read_text())
    h = root / "analysis" / "results" / "main__holdout" / "conclusion.json"
    ho = json.loads(h.read_text()) if h.is_file() else None
    n = report._num
    text = (f"**{c.get('our_model')}**, skill score {n(c.get('skill_score'), 4)} against the "
            f"reference model on the development backtest"
            + (f", {n(ho.get('skill_score'), 4)} on the held-out year" if ho else "")
            + f". Mean CRPS {n(c.get('crps_ours'))} against {n(c.get('crps_reference'))}"
            + (f", and {n(ho.get('crps_ours'))} against {n(ho.get('crps_reference'))} on the "
               f"holdout" if ho else "") + ".")
    return ["## The reported conclusion", "", text, "",
            "It is one member of a distribution over the whole perturbation set — see "
            "[05_stability](analysis/05_stability/README.md) and the claims that rest on it.", ""]


def _mermaid_tree(tree: Tree, by_node: dict[str, list[dict]]) -> list[str]:
    ids = {rel: f"n{i}" for i, rel in enumerate(tree.order)}
    lines = ["```mermaid", "flowchart LR"]
    for rel in tree.order:
        n = len(by_node.get(rel, []))
        label = Path(rel).name + (f"<br/><i>{n} claim{'s' * (n != 1)}</i>" if n else "")
        lines.append(f'  {ids[rel]}["{label}"]')
    for rel in tree.order:
        for k in tree.children(rel):
            arrow = "-.->" if k in tree.not_taken and rel not in tree.not_taken else "-->"
            lines.append(f"  {ids[rel]} {arrow} {ids[k]}")
    lines.append("  classDef notTaken stroke-dasharray:5 4,color:#888,stroke:#999")
    lines.append("  classDef claims stroke-width:2.5px")
    taken_with_claims = [ids[r] for r in tree.order if by_node.get(r) and r not in tree.not_taken]
    if tree.not_taken:
        lines.append("  class " + ",".join(ids[r] for r in tree.order if r in tree.not_taken)
                     + " notTaken")
    if taken_with_claims:
        lines.append("  class " + ",".join(taken_with_claims) + " claims")
    lines.append("```")
    return lines


def _tree_list(tree: Tree, by_node: dict[str, list[dict]]) -> list[str]:
    lines = []
    for rel in tree.order:
        depth = len(Path(rel).parts) - 1
        parent = str(Path(rel).parent)
        tag = ""
        if parent in tree.info and tree.info[parent]["kind"] == "alternatives":
            tag = (" — **main path**" if Path(rel).name == tree.info[parent]["main_path"]
                   else " — *not taken*")
        cl = by_node.get(rel, [])
        ctag = (" · " + ", ".join(f"[{c['id']}](claims.md#{c['id'].lower()})" for c in cl)
                if cl else "")
        lines.append(f"{'  ' * depth}- [{Path(rel).name}]({rel}/README.md){tag}{ctag}  ")
        lines.append(f"{'  ' * depth}  {_one_line(tree.info[rel]['claim'], 140)}")
    return lines


def _decisions_page(tree: Tree, effects: Effects, by_node: dict[str, list[dict]],
                    stamp: str) -> list[str]:
    forks = [r for r in tree.order if tree.info[r]["kind"] == "alternatives"]
    rank = {}
    for r in forks:
        e = effects.get(r)
        rank[r] = float(e["development_sensitivity_rank"]) if e else float("inf")
    forks.sort(key=lambda r: (rank[r], tree.order.index(r)))
    band = effects.band

    def fmt(v):
        return f"{v:.4f}" if isinstance(v, (int, float)) else "—"

    lines = ["[overview](README.md) / **judgment calls**", "", "# The judgment calls", "",
             stamp, "",
             f"Every judgment call this analysis made where another choice was also defensible "
             f"is an **alternatives node** in the tree — {len(forks)} of them. Each row below is "
             "one: the question it answers, the child the reported analysis takes (the **main "
             "path**), the children it does not take, and how far the reported conclusion moved "
             "when that one fork was switched to a path not taken, everything else left "
             "alone.", "",
             "**How to read the two right-hand columns.** The conclusion is a skill score "
             "against the reference model, `1 − CRPS_ours / CRPS_reference`. Each figure is "
             "the largest change in that score over the fork's paths not taken. **Bold** means "
             "larger than the spread of our skill score against the reference model's own "
             f"unseeded re-runs — {fmt(band['development'])} on development, "
             f"{fmt(band['holdout'])} on the held-out year — so a figure not in bold has not "
             "been shown to move the conclusion at all. That band is itself one draw of an "
             "unseeded model ([C4](claims.md#c4)), and fork effects do not add up when two are "
             "switched together ([C7](claims.md#c7)). Rows are in order of effect on "
             "development.", "",
             "Why each main path was chosen, and who chose it, is in each fork's `claim.md` "
             "and in the plan's decision log (§4b of "
             "[the plan](../../Human-input/Plans%20for%20AI%20generation/"
             "26-08-22_dengueForecastingCase.md)).", "",
             "| # | Judgment call | Kind | The question | Main path | Not taken "
             "| Moves skill, development | Moves skill, 2010 |",
             "|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(forks, 1):
        info = tree.info[r]
        kids = [Path(k).name for k in tree.children(r)]
        main = info["main_path"] or "—"
        others = ", ".join(f"`{k}`" for k in kids if k != main) or "—"
        e = effects.get(r)
        kind = KIND_LABEL.get(e["kind"], e["kind"]) if e else "—"
        dev = Effects.move(e, "development") if e else "—"
        hold = Effects.move(e, "holdout") if e else "—"
        question = _one_line(info["claim"], 150).replace("|", "\\|")
        cl = by_node.get(r, [])
        ctag = (" · " + ", ".join(f"[{c['id']}](claims.md#{c['id'].lower()})" for c in cl)
                if cl else "")
        lines.append(f"| {i} | [`{r.removeprefix('analysis/')}`]({r}/README.md){ctag} | {kind} "
                     f"| {question} | `{main}` | {others} | {dev} | {hold} |")
    lines += ["", f"Source: [`{FORK_EFFECTS}`](../../{FORK_EFFECTS}), written by "
              "`analysis/05_stability`; the question and the children are each fork's own "
              "`claim.md`.", "", "---", "", stamp, ""]
    return lines


def _claims_page(tree: Tree, all_claims: list[dict], by_node: dict[str, list[dict]],
                 stamp: str) -> list[str]:
    node_ids = {rel: f"s{i}" for i, rel in enumerate(r for r in tree.order if r in by_node)}
    known = {c["id"] for c in all_claims}
    lines = ["[overview](README.md) / **claims**", "", "# The claim collection", "",
             stamp, "",
             f"Every statement the analysis supports — {len(all_claims)} **result claims** — each "
             "bound to the node it rests on and the result files grounding it. A result claim is "
             "a conclusion drawn from a result; the question each node set out to explore, its "
             "*question claim*, is on the node's own page. Generated from "
             "[`Human-AI-collaboration/claims/claims.md`](../../Human-AI-collaboration/claims/claims.md), "
             "the collection the manuscript is written from.", "",
             "## Map", "",
             "Each box is a node of the tree, holding the claims that rest on it. A dotted "
             "arrow is one claim citing another.", "",
             "```mermaid", "flowchart LR"]
    for rel, sid in node_ids.items():
        short = rel.removeprefix("analysis/") if rel != "analysis" else "analysis (root)"
        lines.append(f'  subgraph {sid}["{short}"]')
        lines.append("    direction TB")
        for c in by_node[rel]:
            lines.append(f"    {c['id']}")
        lines.append("  end")
    for c in all_claims:
        text = " ".join(str(c.get(k, "")) for k in ("statement", "scope", "alternatives"))
        for ref in sorted(set(re.findall(r"\bC\d+\b", text)) - {c["id"]},
                          key=lambda x: int(x[1:])):
            if ref in known:
                lines.append(f"  {c['id']} -.-> {ref}")
    lines += ["```", "", "## By node", "", "| Node | Claims |", "|---|---|"]
    for rel in node_ids:
        ids = ", ".join(f"[{c['id']}](#{c['id'].lower()})" for c in by_node[rel])
        lines.append(f"| [`{rel}`]({rel}/README.md) | {ids} |")
    lines.append("")
    for c in all_claims:
        rel = c.get("node", "")
        node_link = f"[`{rel}`]({rel}/README.md)" if rel in tree.info else f"`{rel or '-'}`"
        lines += [f"## {c['id']}", "", _link_claim_ids(c["statement"], ""), ""]
        lines.append(f"- **Node:** {node_link}")
        g = _grounds(c, "../../")
        if g:
            lines.append(f"- **Grounds:** {g}")
        for key, label in (("scope", "Scope"), ("alternatives", "Alternatives")):
            if c.get(key):
                lines.append(f"- **{label}:** {_link_claim_ids(c[key], '')}")
        if c.get("by"):
            lines.append(f"- **By:** {c['by']}")
        lines.append("")
    return lines


def build_tree_md(root: str | Path = ".", out: str | Path = "AI-generated/claim-tree") -> Path:
    root = Path(root).resolve()
    if not (root / "analysis" / "claim.md").exists():
        raise SystemExit(f"no claim tree at {root / 'analysis'}")
    out = root / out
    out.mkdir(parents=True, exist_ok=True)
    # Wholly generated apart from KEEP, so clear it: a node that was removed or renamed
    # must not leave a page behind that the overview no longer links.
    for p in out.iterdir():
        if p.name in KEEP:
            continue
        shutil.rmtree(p) if p.is_dir() else p.unlink()

    report._IGNORED.clear()
    report._IGNORED.update(report._load_ignored(root))
    tree = Tree(root)
    all_claims = claim_collection.load(root)
    by_node: dict[str, list[dict]] = {}
    for c in all_claims:
        by_node.setdefault(c.get("node", ""), []).append(c)

    today, commit = date.today().isoformat(), _commit(root)
    stamp = _stamp(today, commit)
    effects = Effects(root)
    for rel in tree.order:
        _node_page(tree, rel, out, by_node, stamp, effects)
    (out / "claims.md").write_text("\n".join(_claims_page(tree, all_claims, by_node, stamp)))
    (out / "decisions.md").write_text("\n".join(_decisions_page(tree, effects, by_node, stamp)))

    n_alt = sum(1 for r in tree.order if tree.info[r]["kind"] == "alternatives")
    index = out / "README.md"
    index.write_text("\n".join([
        "# The claim tree", "", stamp, "",
        "The analysis is a tree of questions. Each node states a **claim** — its *question "
        "claim*, the question it sets out to explore — and the **result** it found, and each "
        "child answers part of its "
        f"parent. {len(tree.order)} nodes; {n_alt} of them are forks between alternatives, "
        "where the reported analysis takes the main path and the paths not taken stay in the "
        f"tree, complete and runnable. {len(all_claims)} *result claims* — the statements the "
        "analysis ended up supporting — are in the [claim collection](claims.md), each resting "
        "on a node.", "",
        "## Three ways in", "",
        f"- **The judgment calls** — [all {n_alt} forks on one page](decisions.md): what each "
        "decides, which way the reported analysis went, and how far the conclusion moved "
        "when it went the other way.",
        "- **The result claims** — [every statement the analysis supports](claims.md), each linked "
        "to the node and the result file behind it.",
        "- **The tree** — the diagram and the list below; click down from "
        "[the root node](analysis/README.md).", "",
        "**How to read a node page.** **Claim:** is the node's question claim, from its `claim.md`. "
        "**Result:** is what its analysis found, verbatim from the same file. Then come the "
        "result claims from the collection that rest on the node, its children — *sub-analyses*, "
        "which all run, or *alternatives*, of which only the **main path** runs in the "
        "reported analysis — and, under *Material*, links into the node's real folder: "
        "`run.sh` (the main script), `scripts/`, `results/` and `provenance/`. A page marked "
        "*on a path not taken* is complete and was run by the stability analysis, but is not "
        "part of the reported result.", "",
        "To descend a reported number to the per-cell scores it averages, open the HTML "
        "report, `AI-generated/hierarchical-report/index.html`, from a clone.", "",
        *_headline(root),
        "## The tree", "",
        "Solid arrows are the path the reported analysis takes; dashed boxes are paths not "
        "taken. Bold boxes carry claims. The diagram is not clickable — the list below is.", "",
        *_mermaid_tree(tree, by_node), "",
        "## Every node", "",
        *_tree_list(tree, by_node), "",
    ]))
    return index


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=".")
    ap.add_argument("--out", default="AI-generated/claim-tree")
    a = ap.parse_args(argv)
    print(f"wrote {build_tree_md(a.root, a.out)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
