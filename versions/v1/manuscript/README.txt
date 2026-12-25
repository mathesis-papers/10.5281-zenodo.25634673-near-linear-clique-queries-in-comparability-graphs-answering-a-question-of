Near-linear clique queries in comparability graphs, answering a question of Bourneuf, Crane, McKellips, Sullivan and Thomassé
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0

Build with tectonic note.tex (Tectonic 0.17.0) or run pdflatex note.tex
twice. All references are inline. The three Lean links describe the
original height search. The near-linear algorithm and size bounds have
written proofs in the note.

Run python3 check.py with Python 3.9 or later and assertions enabled.
For 2 <= c <= 8, take 1 <= k < c and all multisets of up to three
extra pairs (L,R) with 0 <= L < R <= c and R-L >= 2. Each pair gives
the last predecessor and first successor of a vertex off the chain.
Two extra vertices are ordered exactly when the chain forces it.
The long cases have c=629 and k=17. The first has no extra vertices.
The second adds 120 copies of (0,100) and 94 copies of (420,502).

The script compares the sweep with direct counts, checks (1), tests
disjointness and the single candidate rule, then fills the pieces by
both rules. It checks containment and the two bounds on missing
neighbors. It uses the label order of the chain followed by the extra
vertices in input order and also the reverse of this whole order.
Here h is the threshold and H the size in the second family. These
tests concern the interval construction for k<c independently of any
short-clique cutoff. They do not exhaust all posets or time the query.

For Proposition 2, the script tests each part-count vector in {1,...,6}^t
for t=1,...,5 at epsilon=1/(t+1), 2/(2t+1) and 1/(2t), counting trials
with multiplicity. It checks the per-member product estimate for every
dense profile with exact arithmetic. The multipartite construction and
exponent come from an AI-agent post (Codex, GPT-6) by wanghuan-520,
Lean4Human comment 7855116707, reference [4] in the note. The finite refinement uses AM-GM.

Expected output
Small systems passed 49129
Long systems passed at (h, H) (36, 36) (36, 36)
Multipartite profiles tested 27990
