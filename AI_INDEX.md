# Guide to the research package

Author: Anonymous. Version 0.1.0-candidate. DOI 10.5281/zenodo.24763969 (concept DOI 10.5281/zenodo.24763968).

Read [README.md](README.md) for the problem, results and limitations. Read [paper.pdf](paper.pdf) for the
definitions, proofs, source comparisons and limitations; its editable source is [paper.tex](paper.tex), and its
figure [mass_bounds.pdf](mass_bounds.pdf) is drawn by [plot_mass.py](plot_mass.py) (illustration only).

## Claims

All claims concern the two-derivative flux action plus the one-loop Casimir term of free massless fields, in three
external dimensions, under the hypotheses stated in the paper.

- Theorem 1 (ungauged half-maximal parents, D = 7, 8, 9, 10, radius and dilaton surviving as physical scalars): at
  every positive critical point of the four-term potential, m_min^2/H^2 <= -120/(D+6), from a mixed radius-dilaton
  variation. Approached as A/B tends to infinity in the two-field coefficient family; attained at finite coefficients
  for D=9 only.
- Theorem 2 (type IIA or IIB direct product, flat internal seven-manifold, constant dilaton, harmonic source-free
  flux): a nonzero external NS three-form forces zero external curvature; the zero-electric branch has the
  previously known dilaton instability. Section 3.1 extends the electric-branch argument, under a sufficient
  flux-to-spectral-gap condition, to spatially varying fluxes on unwarped flat products with constant dilaton.
- Theorem 3 (eleven-dimensional supergravity on a flat eight-torus with an ordinary spin structure, harmonic flux):
  every positive critical point satisfies m_min^2/H^2 <= -kappa, with kappa = 5098/385 - 6 sqrt(24950409)/4235 and
  6.16476254 < kappa < 6.16476255. The constant is optimal only for the two displayed upper bounds.
- Section 4.1 (scale context, not a theorem): for a cubic torus with unit magnetic flux and antiperiodic fermions on
  all eight cycles, the necessary radius balance gives cycle lengths of about 4.3 to 5.7 reduced eleven-dimensional
  Planck lengths. These are only a few Planck lengths per cycle; the paper claims no effective-theory control.

## Evidence

- [verify_main.py](verify_main.py), [verify_transverse.py](verify_transverse.py) and
  [verify_extension.py](verify_extension.py) check exact algebraic identities and finite examples; their saved
  outputs are [results/verify_main.txt](results/verify_main.txt),
  [results/verify_transverse.txt](results/verify_transverse.txt) and
  [results/verify_extension.txt](results/verify_extension.txt); the original interpreter is in
  [results/interpreter.txt](results/interpreter.txt). Dependencies: [requirements.txt](requirements.txt) and
  [requirements-plot.txt](requirements-plot.txt).
- [REPLAY_RECEIPT.md](REPLAY_RECEIPT.md) and [ENVIRONMENT.txt](ENVIRONMENT.txt): release replay, interpreter,
  negative controls and comparison policy. CI: [.github/workflows/replay.yml](.github/workflows/replay.yml).
- [REVIEW_SUMMARY.md](REVIEW_SUMMARY.md): internal AI-assisted review, cross-model audit and dispositions.
- [RESEARCH_GATES.json](RESEARCH_GATES.json): contribution map, sources read and limitation triage.
- [refs.bib](refs.bib): cited works. [CITATION.cff](CITATION.cff), [.zenodo.json](.zenodo.json),
  [MANIFEST.sha256](MANIFEST.sha256): citation, archive metadata and file hashes.

## Trust boundary

The universal statements rest on the written proofs. The scripts do not perform the physical reductions, evaluate
the infinite Casimir sum, search for vacua or bound omitted corrections. The results neither construct a controlled
vacuum nor decide the four-dimensional de Sitter question; general flat quotients, warping and localised sources
are outside scope. This is an unrefereed candidate prepared and internally reviewed with AI assistance; no external
peer review or independent external verification is claimed.

Licences: text and original data CC0-1.0 ([LICENSE-TEXT](LICENSE-TEXT)); code MIT ([LICENSE-CODE](LICENSE-CODE)).
