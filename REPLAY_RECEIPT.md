# Replay receipt — 0.1.0-candidate

Date: 2 December 2026. Replayed by the Evidence Press publication agent from a fresh copy of the approved candidate,
with the package root as working directory (see `ENVIRONMENT.txt` for the exact command and interpreter).

| Run | Exit | stderr | Output compared with `results/` |
|---|---|---|---|
| `verify_main.py` under `-O` | 0 | empty | `verify_main.txt` byte-identical |
| `verify_transverse.py` under `-O` | 0 | empty | `verify_transverse.txt` byte-identical |
| `verify_extension.py` under `-O` | 0 | empty | `verify_extension.txt` byte-identical |
| altered `verify_main.py` (first exponential weight 24 → 25) | 1 | `RuntimeError: four exponential weights` | — |
| altered `verify_transverse.py` (exterior-cube coefficient 216/7 → 217/7) | 1 | `RuntimeError: exterior-cube quadratic form` | — |
| altered `verify_extension.py` (mixed winding derivative constant 1600 → 1601) | 1 | `RuntimeError: mixed winding derivative` | — |

Interpreter printed inside the run: CPython 3.12.11, SymPy 1.14.0, `sys.flags.optimize` = 1.

Earlier, the candidate's lead ran all three checkers in normal and optimized mode with identical output, and the same
three alterations in both modes. After this replay only the title-page DOI of `paper.tex`, the rebuilt `paper.pdf`,
`README.md` and the release records changed; the checkers, `results/`, the figure and the requirements files are
byte-identical to the replayed files. GitHub Actions repeats the checks on Linux on every push
(`.github/workflows/replay.yml`).

What the checks establish: exact algebraic identities (exponential weights, Hessians, the exterior-cube quadratic
form, winding-trace and mixed-direction derivatives, the crossing polynomial) and rational enclosures of r_star and
kappa, plus finite examples (175 Lorentzian flux pairs, 630 basis and polarisation tests, four rational winding
directions). The universal statements and the physical reductions rest on the written proofs. The Section 4.1 scale
estimate is a separate numerical calculation by the lead and is not replayed by these scripts.
