# Chapter 2 synthetic dataset — MIMO spectra

This dataset contains a two-input, two-output stochastic system for
Simulation 08.

The source record contains:

- `u`: the two-dimensional input;
- `e`: the two-dimensional white-noise disturbance;
- `y0`: the clean output;
- `v`: the filtered disturbance output;
- `y`: the measured output.

Files:

- `data.npz` contains all vector signals and covariance matrices.
- `metadata.json` records the matrix transfer functions.
- `generate_data.py` regenerates the data with the same seed.

Generate it from the repository root:

```text
python datasets/ch02/synthetic/mimo-spectra/generate_data.py
```
