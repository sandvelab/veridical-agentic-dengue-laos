# Human-AI-collaboration

The work product, and the bridge that connects it to the analysis (Rule 9).

| Path | Holds |
|---|---|
| `claims/` | The claim collection — every statement the analysis supports, bound to the result grounding it. 48 result claims |
| `manuscript/` | [The write-up](manuscript/26-09-05_illustratingCase.md), written from the result claims, with a provenance sidecar mapping each passage to the ones it rests on |

The direction is one-way: results → result claims → manuscript. Nothing enters the manuscript
that is not in the claim collection, and no result claim exists without a pointer to a stored
result.

**Two kinds of claim.** The claims in this folder are *result claims*: conclusions drawn from
results, written after the analysis ran. They are not the *question claims* of the analysis
tree, where each node's `claim.md` holds the question that node sets out to explore, written
before it ran. The file names differ by one letter: `claim.md` per node, `claims.md` here.

## Reading it

**A result claim** is a short block in [`claims/claims.md`](claims/claims.md):

```
## C6
Under case weighting a required baseline beats the model this project reports, …
grounds: analysis/05_stability/results/distribution.json · …/distribution_rows.csv
node: analysis/05_stability
scope: development; the persistence baseline is the winner in those five rows, …
by: agent-autonomous
```

The statement; the result files it rests on; the node of the tree that produced them; the
limits within which it holds; where relevant, the alternatives that would have supported
something different; and who made the call. The same collection, with every link clickable and
a map of which node each claim rests on, is
[`AI-generated/claim-tree/claims.md`](../AI-generated/claim-tree/claims.md).

**A sentence in the write-up** traces back through the
[sidecar](manuscript/26-09-05_illustratingCase_sidecar.md): find the passage's row, read the
claim it names, open the claim's `grounds`, and open the `provenance/` record of the script
that wrote that file, which names the script's digest and the commit. A passage resting on no
claim is marked there as *design*, *record* or *judgment* instead.

Good claims to start with: **C1** (the reported score as one member of a distribution),
**C6** (a reasonable weighting under which a baseline wins), **C23** (a margin the evaluation
cannot separate), **C26** (fitting the pool's weights cost more than it bought) and **C37**
(every model this project wrote reproduces byte for byte; the reference does not).
