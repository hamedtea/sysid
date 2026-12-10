# Chapter 2 synthetic dataset — finite-record filtering

This dataset is used by Simulation 06 to illustrate Theorem 2.1.

It contains:

- a bounded two-tone input `w`;
- `s_true`, generated with a long prehistory;
- `s_finite`, generated from the retained record with zero initial
  conditions.

The filter is

```math
G(q)=\frac{0.8q^{-1}}{1-0.6q^{-1}}.
```

Files:

- `data.npz` contains the input and both output records.
- `metadata.json` records the theorem-bound parameters.
- `generate_data.py` regenerates the data.

Generate it from the repository root:

```text
python datasets/ch02/synthetic/finite-record-filtering/generate_data.py
```
