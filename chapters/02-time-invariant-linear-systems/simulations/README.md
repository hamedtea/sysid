# Chapter 2 Simulations

This directory contains the numerical experiments for Chapter 2. Each
simulation should connect a known input-output model to a theoretical result
from Ljung (1999).

The generation rules, canonical system, input choices, noise model, and
verification checks are documented in
[synthetic-data-guide.md](../synthetic-data-guide.md).

## Experiments

1. [Impulse response and sampling](01-impulse-response-sampling/) — equations (2.1)--(2.6)
2. [Sinusoidal response](02-sinusoidal-response/) — equations (2.32)--(2.36)
3. [DFT and Parseval](03-dft-and-parseval/) — equations (2.37)--(2.44)
4. [Periodogram](04-periodogram/) — equation (2.43)
5. [Filtered white noise](05-filtered-white-noise/) — equation (2.70)
6. [Finite-record filtering](06-finite-record-filtering/) — Theorem 2.1
7. [Ergodicity](07-ergodicity/) — Theorem 2.3
8. [MIMO spectra](08-mimo-spectra/) — equations (2.90)--(2.96)
9. [Spectral factorization and ARMA](09-spectral-factorization-arma/) — equations (2.84)--(2.87)
10. [Mixed deterministic and stochastic signals](10-mixed-deterministic-stochastic/) — equations (2.71)--(2.73)

Each experiment should eventually contain:

- a Python script or notebook;
- a short README describing the experiment;
- saved figures;
- a reference to generated data and metadata;
- numerical verification tests.
