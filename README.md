# Composite Exchange and Force Readings

*Common motion, signed transfer and unresolved interiors*

**Serdar Yaman** · [ORCID 0009-0005-8060-5126](https://orcid.org/0009-0005-8060-5126) · The Mathematics of Relational Organisation · Volume VIII · Review edition · December 2026

[Read the PDF](composite-exchange-and-force-readings.pdf) · [Manuscript](composite-exchange-and-force-readings.md) · [Notation](CONVENTIONS.md) · [Sections](sections.csv) · [Result index](results.csv) · [Proofs](proofs/README.md) · [GitHub repository](https://github.com/Mathematics-of-Relational-Organisation/composite-exchange-and-force-readings)

Two composites can agree in their separate states, joint spectrum and correlation cost and still respond at different rates. We reduce a matched exchange to its boundary action, identify the information needed for uninterrupted prediction and test what changes when partners are replaced. The same exchange gives common approach, signed transfer and a scalar oscillation. A separately controlled experiment compares two receivers coupled to one source. We end by relating the exchange rate to a clock reading under a specified alignment.

## Reading the argument

Read first — Volume VII · [*The Organisation of Matter*](https://doi.org/10.5281/zenodo.25242311).

| Chapter | First entry | Page |
|---|---|---:|
| 1 · One exchange with unresolved interiors | Theorem 1.1 | 5 |
| 2 · Work, common approach and signed transfer | Proposition 2.1 | 9 |
| 3 · Scalar response and its inverse | Theorem 3.1 | 18 |
| 4 · What the separate inventories miss | Theorem 4.1 | 23 |
| 5 · One source, two receivers and a clock | Theorem 5.1 | 29 |
| 6 · Alignment, relative rates and the gravity comparison | Proposition 6.1 | 39 |

Figure VIII.1 compares approach with signed cost change. Figures VIII.2 and VIII.3 show the scalar response and the effect of pairing equal inventories. Figure VIII.4 compares two clock couplings. Table VIII.1 brings the five readings together.

The [result addresses](proofs/addresses.tsv) pair each earlier identifier with its printed number, page and proof support. The [equations](proofs/equations.tsv), [sections](proofs/sections.tsv) and [prerequisites](proofs/prerequisites.tsv) give the other correspondences.

## Evidence and reproduction

The 47-page manuscript has 29 numbered entries and four figures. The [proof guide](proofs/README.md) separates written arguments from formal support. The [statement index](proofs/Statements.md) gives the exact types of 49 selected theorems. The [Lean package](lean/README.md) contributes one local module. The [kernel audit](proofs/verification.json) covers 302 modules and 12,564 logical declarations including prerequisites and generated terms.

The [finite checks](examples/diagnostics.py) include the curvature and third-derivative formulas, type probabilities and source admission tests. The [figure checks](examples/diagrams.py) and [scalar calculations](examples/matter.py) check the plotted values. The clock comparisons assume the preparation and calibration specified in the text.

The PDF, Markdown and [examples](examples/checks.py) can be used separately. For a local file check and the examples, run these commands in this directory with Python 3.10 or later.

~~~sh
python3 -B tools/release.py
make examples
~~~

For the full verification, unpack the software archives for Volumes I–V and VII listed below beside this directory. Keep the directory names and versions in [DEPENDENCIES.json](DEPENDENCIES.json). Install Make, Poppler and the Lean toolchain specified in [lean-toolchain](lean/lean-toolchain). Run these commands here to obtain the pinned Mathlib caches in dependency order and check all seven packages.

~~~sh
(cd ../what-present-relations-determine/lean && lake exe cache get)
(cd ../distinctions-in-relation/lean && lake exe cache get)
(cd ../native-dynamics-and-reachability/lean && lake exe cache get)
(cd ../records-and-prediction/lean && lake exe cache get)
(cd ../persistence-formation-and-release/lean && lake exe cache get)
(cd ../the-organisation-of-matter/lean && lake exe cache get)
(cd lean && lake exe cache get)
make check
~~~

Use `make pdf` with Pandoc, XeLaTeX and Poppler to regenerate the PDF and page indexes in a working copy. Check the [distributed files](SHA256SUMS) before typesetting. The [environment](ENVIRONMENT.md) records the reference toolchain.

## Citation and reuse

Serdar Yaman, *Composite Exchange and Force Readings — Common motion, signed transfer and unresolved interiors*. The Mathematics of Relational Organisation · Volume VIII, review edition, December 2026. [10.5281/zenodo.25243817](https://doi.org/10.5281/zenodo.25243817)

For a formal claim, cite the section or result number, the Lean declaration and the [formal companion](CITATION.cff), version 1.0.0. [10.5281/zenodo.25243844](https://doi.org/10.5281/zenodo.25243844)

Use the exact sibling editions in [the dependency manifest](DEPENDENCIES.json). The digests refer to the corresponding `SHA256SUMS` files.

- Volume I · `what-present-relations-determine` · 1.0.0 · [Companion ZIP](https://doi.org/10.5281/zenodo.25184290)
- Volume II · `distinctions-in-relation` · 1.0.0 · [Companion ZIP](https://doi.org/10.5281/zenodo.25186574)
- Volume III · `native-dynamics-and-reachability` · 1.0.0 · [Companion ZIP](https://doi.org/10.5281/zenodo.25219010)
- Volume IV · `records-and-prediction` · 1.0.0 · [Companion ZIP](https://doi.org/10.5281/zenodo.25220280)
- Volume V · `persistence-formation-and-release` · 1.0.0 · [Companion ZIP](https://doi.org/10.5281/zenodo.25221018)
- Volume VII · `the-organisation-of-matter` · 1.0.0 · [Companion ZIP](https://doi.org/10.5281/zenodo.25242375)

The [reference environment](ENVIRONMENT.md) lists the build tools and external dependencies.

**© 2026 Serdar Yaman. All rights reserved.**

Readers may download and read this review edition for personal use. This permission excludes redistribution, republication and sale, including print-on-demand copies. Applicable legal exceptions and independent platform permissions remain unaffected. See the [personal reading terms](LICENSE-DOCS). Only the original Lean 4 and Python code is released under [Apache 2.0](LICENSE-CODE). See [licence scope](LICENSING.md).

## Authorship and use of AI

Serdar Yaman developed the framework, chose the research questions and directed the work. He used large language models and AI agents extensively to develop and refine mathematical definitions, theorem statements and proofs, to produce the Lean formalisations and to draft and revise the text. The author takes responsibility for the mathematics, software and interpretations.
