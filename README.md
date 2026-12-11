# Navier–Stokes Dynamics — Revision 13

## Spectral transfer, pressure-independent exclusion and conditional continuation for three-dimensional Navier–Stokes dynamics

**Author:** Takenari Fujio  
**Version:** Rev13  
**Date:** 11 December 2026  
**Status:** Preprint published on Zenodo; repository prepared for public release.  
**Preprint DOI:** [10.5281/zenodo.25088929](https://doi.org/10.5281/zenodo.25088929)

## 1. Research Overview

This repository accompanies the mathematical manuscript
*Spectral transfer, pressure-independent exclusion and
conditional continuation for three-dimensional Navier–Stokes
dynamics*.

The research investigates analytical and computational
approaches to the unforced three-dimensional Navier–Stokes
equations, with particular emphasis on spectral instability,
pressure-independent exclusion, rigorous numerical
certification, and nonlinear continuation.

The principal objective is to develop mathematically
transparent methods that can be independently examined,
reproduced, challenged, and extended.

The manuscript itself is not included in this repository.

## 2. Mathematical Architecture

### Wall A — Linear Amplification

Four complementary strategies are investigated:

- Alpha: anisotropic spectral reduction.
- Beta: two-stage Duhamel feedback decomposition.
- Gamma: three-dimensional quasimodes and block cones.
- Delta: integrated rigorous certification.

The combination of spectral and evolution-operator
arguments provides a route to exponential endpoint
amplification for a generalized family of exact unforced
background flows, using an established two-dimensional
instability result.

The original fixed-background Wall A problem remains open
within the present work.

### Wall B — Nonlinear Singularity Formation

The nonlinear research programme distinguishes three
mathematical obligations:

| Gate | Mathematical objective | Current status |
| --- | --- | --- |
| B1 | Nonzero whole-space recurrent profile | Partial results and exclusion certificates |
| B2 | Solenoidal finite-energy localization | Localization lemma under explicit assumptions |
| B3 | Nonlinear tracking and finite-time breakdown | Conditional results; unresolved hypotheses |

The present results identify potential mathematical
interfaces with the profile-to-breakdown strategy proposed
by Alpöge and Buckmaster.

Any combined conclusion requires verification of all
necessary hypotheses and compatibility conditions.
No unavailable external numerical witness is assumed
to have been certified.

## 3. Computational Evidence

The Rev13 computational package contains the following
algebraic, symbolic, and model-based checks:

| Verification category | Cases | Result |
| --- | ---: | --- |
| Bordered operator models | 160 | 136 satisfy the block criterion |
| Gaussian trial/profile-frequency conditions | 196 | 151 strict exclusion margins |
| Rational moment recurrence checks | 108 | Exact arithmetic checks |
| Scalar cone model cases | 24 | Algebraic checks |
| Polynomial localization checks | 84 | Symbolic checks |
| Total | 572 | Heterogeneous verification cases |

The 196 Gaussian entries represent 49 prescribed
template/frequency-mode combinations across four frequency
half-widths. They are not 196 distinct PDE solutions.

A failed sufficient condition is inconclusive.
The number of successful tests must not be interpreted
as a percentage of the Millennium Prize problem solved.

## 4. Repository Contents

| File | Purpose |
| --- | --- |
| audit.py | Exact-arithmetic and symbolic verification |
| figures.py | Generation of research figures |
| requirements.txt | Python dependencies |
| hilbert.csv | Bordered operator model results |
| gaussian.csv | Pressure-independent exclusion tests |
| moment.csv | Rational moment checks |
| cone.csv | Scalar cone verification |
| summary.json | Computational summary |
| replay_log.txt | Local reproduction record |
| SHA256SUMS | File integrity manifest |
| figs/ | Seven high-resolution research figures |
| LICENSE | MIT license for the Python source code |
| LICENSE-DATA.md | CC BY 4.0 notice for data and figures |

The figure formal_growth.png uses inherited Rev12 monomial
counts rather than an independent reproduction of the
complete exterior recurrence.

## 5. Reproduction

Tested Python version: 3.13.5.

Use a separate working copy because the scripts overwrite
generated outputs.

Create an isolated Python environment:

```sh
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Alternatively, on Linux or macOS:

```sh
source .venv/bin/activate
```

Install dependencies and execute:

```sh
python -m pip install -r requirements.txt
python audit.py
python figures.py
```

Run Python with assertions enabled.
Do not use the -O optimization flag.

The recorded local replay reproduced all four CSV files
and summary.json byte-for-byte.

This computational agreement does not constitute
independent verification of the analytical proofs.

## 6. Mathematical Scope and Limitations

The repository distinguishes:

- Analytical implications under explicit hypotheses.
- Exact finite arithmetic certificates.
- Formal symbolic constructions.
- Exploratory numerical results.
- Unresolved mathematical proof obligations.

The original fixed-background Wall A certificate,
a positive nonzero-profile existence certificate for B1,
and a completed nonlinear tracking certificate for B3
are not included.

The full Rev12 source archive and the external numerical
witness proposed by Alpöge and Buckmaster are not included.

The inherited Rev12 computations have not all been
independently replayed.

No unconditional proof of finite-time blow-up or
complete resolution of the Navier–Stokes Millennium
Prize problem is claimed.

## 7. Independent Mathematical Review

Independent mathematical scrutiny is welcomed.

Reviewers are encouraged to examine the analytical
arguments, identify missing hypotheses, seek
counterexamples, reproduce the numerical certificates,
and report any mathematical or computational errors.

No predetermined assessment is requested.

The purpose of independent review is to establish the
validity, limitations, originality, and reproducibility
of the stated mathematical contributions.

## 8. AI Methodology

Generative artificial intelligence provided substantial
assistance in mathematical exploration, proof formulation,
symbolic computation, software implementation,
visualization, and manuscript preparation.

AI-generated arguments and computational outputs are
not substitutes for independent mathematical verification.

The author is responsible for reviewing and understanding
the mathematical claims and for ensuring the accuracy,
originality, and integrity of the research before
public release or journal submission.

## 9. Licensing

The repository contains separate licensing notices:

- Python source code: MIT License, as specified in LICENSE.
- Research data and original figures: Creative Commons
  Attribution 4.0 International (CC BY 4.0), as specified
  in LICENSE-DATA.md.

These notices apply only to materials for which the
licensor holds the relevant rights.

Third-party materials and manuscript files are not
automatically covered by these licenses.

Final redistribution-rights verification remains a
requirement before public release.

## 10. Citation

Fujio, T. (2026).

*Spectral transfer, pressure-independent exclusion and conditional continuation for three-dimensional Navier–Stokes dynamics.*

Revision 13. Zenodo.

Published: 11 December 2026.

**Preprint DOI:** https://doi.org/10.5281/zenodo.25088929

**Concept DOI:** https://doi.org/10.5281/zenodo.25040818

Please cite the version-specific DOI when referring to Revision 13.

## 11. Release Status

The accompanying Rev13 preprint was published on Zenodo
on 11 December 2026 at 21:32 JST.

https://doi.org/10.5281/zenodo.25088929

This repository accompanies the preprint and provides
computational materials for independent mathematical
scrutiny and reproducibility.

The preprint has not been peer reviewed.

The analytical proofs remain subject to independent
specialist examination. No complete solution of the
Navier–Stokes Millennium Prize problem is claimed.

The SHA256SUMS manifest identifies the files in the
corresponding repository snapshot.

Public distribution remains subject to the applicable
licensing terms and confirmation of redistribution rights.
replay package and must be refreshed for the final
release snapshot.
