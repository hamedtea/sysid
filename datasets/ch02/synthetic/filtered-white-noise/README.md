# Chapter 2 synthetic dataset — filtered white noise

This stochastic dataset is used by Simulation 05 to verify the spectrum of

```math
v(k)=\frac{1}{1-0.7q^{-1}}e(k),
\qquad
\operatorname{var}(e(k))=0.25.
```

The dataset uses $N=4096$ retained samples, a burn-in of $1000$ samples, and
random seed $42$.

Files:

- `data.npz` contains $e(k)$ and $v(k)$.
- `metadata.json` records the filter, noise, and sampling parameters.
- `generate_data.py` regenerates the record with the same seed.

Generate it from the repository root:

```text
python datasets/ch02/synthetic/filtered-white-noise/generate_data.py
```
