# Simulation 02 — Inverse Filter and Innovation Recovery

This experiment implements equations (3.4)–(3.11), with emphasis on
equation (3.6):

```math
v(t)=H(q)e(t),
\qquad
e(t)=H^{-1}(q)v(t).
```

Use one stable, inversely stable noise filter and one stable but non-inversely
stable filter. Compare the recovered innovation with the true white-noise
sequence and show the effect of an unstable inverse.

The generated metadata records the poles and zeros of both filters. The
runner creates a figure comparing stable innovation recovery with the
unstable inverse of a non-minimum-phase filter.

The generator applies both filters to a full burn-in record before saving the
retained samples. If the inverse is recomputed using only the saved NPZ
archive, the first retained sample lacks one preceding disturbance sample;
therefore the causal finite-record check starts at sample 1. The stored
full-record recovery is checked at every saved sample.

## Reproduce

From the repository root:

```bash
python datasets/ch03/synthetic/inverse-filter-and-innovation/generate_data.py
python chapters/03-simulation-prediction-control/simulations/02-inverse-filter-and-innovation/run_experiment.py
python chapters/03-simulation-prediction-control/simulations/02-inverse-filter-and-innovation/test_experiment.py
```

The reusable dataset is stored in
`datasets/ch03/synthetic/inverse-filter-and-innovation/`.
