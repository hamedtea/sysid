# Chapter 2 Simulations

This directory contains the numerical experiments for Chapter 2. Each
simulation should connect a known input-output model to a theoretical result
from Ljung (1999).

The generation rules, canonical system, input choices, noise model, and
verification checks are documented in
[synthetic-data-guide.md](../synthetic-data-guide.md).

## Planned experiments

1. Impulse response and sampling — equations (2.1)--(2.6)
2. Sinusoidal response — equations (2.32)--(2.36)
3. DFT and Parseval — equations (2.37)--(2.44)
4. Periodogram — equation (2.43)
5. Filtered white noise — equation (2.70)
6. Finite-record filtering — Theorem 2.1
7. Ergodicity — Theorem 2.3
8. MIMO spectra — equations (2.90)--(2.96)
9. Spectral factorization and ARMA — equations (2.84)--(2.87)
10. Mixed deterministic and stochastic signals — equations (2.71)--(2.73)

Each experiment should eventually contain:

- a Python script or notebook;
- a short README describing the experiment;
- saved figures;
- generated data and metadata;
- numerical verification tests.
