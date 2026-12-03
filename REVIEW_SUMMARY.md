# Review summary (internal, AI-assisted)

This release has had internal AI-assisted review only. It is not peer review, independent external reproduction or
formal verification.

## What was done (2 December 2026)

1. The candidate was prepared by a lead running Codex (model gpt-6-astra). The retained primary sources (Valeixo
   Bento and Montero 2026, both papers and the erratum; Aparici, Basile and Risso; Aparici, Basile, Valeixo Bento and
   Montero; Álvarez-García, Basile, Chen and Vafa; Parameswaran and Serra; Hohm, Sen and Zwiebach;
   Figueroa-O'Farrill and Hustler) were read in their primary text, and the Evidence Press corpus was searched for
   overlap.
2. A combined five-role review (editor, methodology, domain, perspective, devil's advocate) by one Codex worker. Its
   five perspectives are simulated roles of one model, not five independent reviewers. It found no proof failure.
3. One revision round with a bounded extension: a mixed size-shape metric variation combined with the transverse
   shape trace improves the eight-torus bound from m_min^2/H^2 <= -4 to <= -kappa, kappa approximately 6.16476.
4. A targeted Codex follow-up of the changed proofs. It found one checker label mismatch at zero electric flux,
   which was repaired (the radial value -9 is now checked directly).
5. A cross-model audit by Claude (Anthropic), recorded as AI-assisted adversarial review. It re-derived the canonical
   normalisations, the Theorem 1 Hessian and determinant, the type II trace and gap estimate, and, with independent
   numerical and symbolic checks, the winding shape trace, the magnetic coefficient 216/7, the mixed-direction
   derivative, the weights-to-bounds chain and kappa to 30 digits. It found no blocking issue; its requested actions
   are listed below.
6. The lead then completed the audit actions, rebuilt the PDF, inspected all ten pages and replayed the checkers.
   The additions after the audit received local checks and a same-context readback, not a second cross-model audit.

No reviewer or model found an error in a theorem. No theorem inequality, hypothesis or scope was changed by the audit.

## Main objections and how they were resolved

| Objection | Resolution |
|---|---|
| Fixed electric charge and physical torus metric modes were compressed | Section 4 defines the local Page representative, holds axions and magnetic and dual coefficients fixed, and shows that the block variations preserve the electric normal direction; constant metric variations are shown to be physical torus moduli |
| Acceptance logic based on `assert` would vanish under `python -O` | All checkers raise explicit exceptions; one altered value per checker fails under `-O` |
| Close literature cited too late | The introduction credits the Casimir formalism, the numerical anti-de Sitter shape instabilities, the full-shape Laplacian method and parametric-control work; no new full-shape method is claimed |
| Spectral-gap system and projections underspecified | Section 3.1 lists the component bundles, norms, operator norm and both projections |
| Parent action contains terms outside the displayed potential | Restricted to the ungauged action with no nonabelian scalar potential, constant spectator moduli and a surviving radius and dilaton |
| Regime of validity (Claude audit): are the excluded candidates in a controlled regime? | New Section 4.1: a conditional cubic-torus radius balance with unit magnetic flux and antiperiodic fermions on all eight cycles gives cycle lengths of about 4.3 to 5.7 reduced eleven-dimensional Planck lengths, only a few Planck lengths per cycle; increasing flux shrinks them. No effective-theory control, weak coupling or full critical point is claimed |
| Axion stationarity and the M2 tadpole (Claude audit) | The four-form condition is identified as internal axion stationarity; the source-free tadpole follows from the factorisation for nonzero electric flux |
| Abstract overstated the varying-flux extension (Claude audit) | Restricted to unwarped flat products with constant dilaton |
| "Sharp" in Theorem 1 (Claude audit) | Stated precisely: approached as A/B tends to infinity; attained at finite coefficients for D=9; not attained for D=7, 8, 10 (an exact check showed that a blanket non-attainment wording would be false) |
| Contraction-sign convention in Theorem 2 (Claude audit) | The opposite sign forces both norms to vanish; the curvature conclusion holds either way |
| Context for non-specialists (Claude audit) | De Sitter has no Breitenlohner-Freedman allowance; Page charge, spin structure and Rayleigh quotient glossed at first use |

## Limits that remain

The results concern the displayed two-derivative potentials plus the free massless Casimir term and the stated flux,
geometry and field-content assumptions. They neither construct a controlled vacuum nor bound omitted corrections.
The candidate critical points on the eight-torus sit at only a few reduced Planck lengths per cycle, where this
leading-order potential carries no control guarantee. General flat quotients, warping and localised sources need
other arguments. The physically relevant four-dimensional question is not decided. The literature search was of
limited scope and is not a novelty certificate.
