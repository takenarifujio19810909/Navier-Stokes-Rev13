# Rev13 — local numerical and symbolic replay (PRIVATE REVIEW DRAFT)

This package accompanies `Manuscript_Rev13_review.pdf`, *Spectral transfer, pressure-independent exclusion and conditional continuation for three-dimensional Navier–Stokes dynamics*, Rev13, 11 December 2026. It is for the author's review and independent specialist scrutiny; **not approved for public release**. The manuscript itself is not included in this archive.

## Scope

- `audit.py` regenerates `hilbert.csv`, `gaussian.csv`, `moment.csv`, `cone.csv` and `summary.json` from the specified algebraic/model tests, including the symbolic localization and highest-harmonic checks. Run with assertions enabled (do not use `python -O`).
- `figures.py` generates the seven PNG figures in `figs/` from the analytic formulas, recorded values and new CSV data. Figure `formal_growth.png` uses inherited Rev12 monomial counts, not an independent replay of the full exterior recurrence.
- `replay_log.txt` records a local rerun; all four CSV files and the summary JSON were compared byte-for-byte against the files used in Rev13. This check does not constitute third-party review or verification of the analytic proofs.
- `SHA256SUMS` identifies the supplied bytes; it is not a proof of mathematical correctness.

## Reproduction

Tested interpreter: Python 3.13.5. Use a new working copy; commands overwrite the generated outputs. Install the pinned dependencies in an isolated environment, then run:

```sh
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate
python -m pip install -r requirements.txt
python audit.py
python figures.py
```

Expected counts: 160 bordered model systems (136 meet the block gate), 196 Gaussian trial/profile-frequency conditions (151 strict exclusion margins), 108 rational moment recurrence checks, 24 scalar cone model cases, 84 polynomial localization checks. The 196 entries are 49 prescribed template/frequency-mode combinations across four frequency half-widths, not 196 distinct PDE solutions. The data do not certify any nonzero exact Navier–Stokes profile. A failed sufficient gate is inconclusive.

## Release limitations

No full Rev12 source archive, external numerical witness, original fixed-background Wall A certificate, B1 positive existence certificate, or B3 nonlinear tracking certificate is included. The inherited Rev12 tables have not all been replayed. The present manuscript requires author approval, review of the mathematical claims and cited works, reconciliation with related submissions, and clearance of redistribution rights. Do not treat this archive as a complete verification of the Millennium Prize problem or as an end-to-end reproducibility package for all prior revisions.

No public redistribution license has been selected or granted through this README. The author must verify rights and select the appropriate licenses before a public release.
