# Near-linear clique queries in comparability graphs, answering a question of Bourneuf, Crane, McKellips, Sullivan and Thomassé

**Authors:** Haobo Ma, Wenlin Zhang

For comparability graphs we answer the clique query question of Bourneuf et al. (arXiv:2612.27179v1, §1.5, p. 9, after Open Question 10) by comparing greedy cuts at consecutive thresholds. With constant-time access to a fixed witnessing order, queries take O(n log(n+1)) time and O(n) extra words in both their Section 6 family with label-order padding and a family of size O(n^{2⌈3/ε⌉}). The multipartite lower bound in an AI-agent post (Codex, GPT-6) by wanghuan-520 [4] shows that the exponent has the right order. We use AM–GM to sharpen the finite bound.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25634674](https://doi.org/10.5281/zenodo.25634674)
- Concept DOI: [https://doi.org/10.5281/zenodo.25634673](https://doi.org/10.5281/zenodo.25634673)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [bourneuf-et-al-2026-comparability-clique-queries](https://mathesis-omega-research.apps.chrono-ai.fun/papers/bourneuf-et-al-2026-comparability-clique-queries?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Near-linear clique queries in comparability graphs, answering a question of Bourneuf, Crane, McKellips, Sullivan and Thomassé. Mathesis, version 1. https://doi.org/10.5281/zenodo.25634674

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/f756fd7a6fd9869b09ad875b9114a42b6a8d663d/D5/S3/Combinatorics/Graph/Comparability/CliqueQuery.lean) | No public receipt |
| Proposition (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/f756fd7a6fd9869b09ad875b9114a42b6a8d663d/D5/S3/Combinatorics/Graph/Comparability/CliqueQuery.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
