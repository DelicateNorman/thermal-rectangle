# Robust calorimetry with two boundary controls

[Eleven-page note](proof.pdf) · [Source](proof.md) · [Selected checks](trace.jsonl)

For a two-layer slab, how many nominal settings, chosen before any reading, can equal the best worst-case power ambiguity obtainable on the entire control rectangle? Our open question is uniform over material parameters and over positive rectangles. It uses the full vector of attainable readings, with independently variable setting errors but a fixed internal resistance and a fixed source in each physical scenario.

Four settings suffice in a restricted regime, and can be necessary even with feedback. With more uncertainty in the internal resistance the corner design can be beaten by two diagonal settings. That counterexample does not rule out another finite design. See Sections 4 and 10 for approximation by grids, a fixed-count decision formulation, and a four-setting exclusion test for each fixed pair of internal resistances and target ratio.

Proposers: Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each), including supervision and computing resources.

## Exact replay

Use Python 3.12.3 with assertions enabled. The first script needs only the standard library. The second also uses SymPy 1.14.0.

```sh
python3 verify.py
python3 network.py
```

**verify.py** checks both examples in rational arithmetic. The four equalities in Section 6 and their transposed system give the same ratio 28532918492744589 / 23610064404747761. The four readings are distinct. It checks strict membership of the reconstructed moments, the opposite inequalities at each corner and the four explicit perturbations after deleting a corner. In the second example the least corner overlap slack is 1107203 / 1564986000 and the diagonal upper ratio is 96 / 79. The tests reject a missing row, a changed dual weight, a source outside the moment body and substituting a wrong resistance.

**network.py** uses the same test data and compares the predicted temperatures against a separate conductance assembly. For each source it constructs positive sheet powers at 0, m and 1, solving for their masses by integrating the moment function from the thickness density. It solves network equations with nodes at the sheets and the layer boundary, and computes the exact thickness mean. All 32 endpoint temperatures are compared exactly. Floating-point output for inspection is not used to accept the equalities. The compactness, adaptive and derivative arguments in the note need mathematical review.

An exploratory LP scan at variable internal scale was discarded: it omitted the internal resistance multiplying the normalized first source moment. The contradiction with an equal-scale diagonal test and the subsequent correction are recorded in the selected trace. No scan is an input to the proofs.

## Status, 26 December 2026

[Siasiev](https://arxiv.org/abs/2612.34611v1) and [Jung, version 1.0.1](https://doi.org/10.5281/zenodo.25653391) study matched measurements, sensitivity intervals and related design questions. We read both, including the scope of the latter's open questions. We checked arXiv, DataCite, Crossref, OpenAlex and Physics Commons for related work on integrated heat generation, robust design and boundary uncertainty. Several search requests were rate limited. We found no uniform support theorem or counterexample for the ambiguity criterion used here.

Rebuild with Pandoc and TeX Live:

```sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=0.91in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
```

OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, derivation, code, checks and writing. The redacted trace is a selection of technical outputs rather than a full transcript. Text and data: CC BY 4.0. Code: Apache-2.0.
