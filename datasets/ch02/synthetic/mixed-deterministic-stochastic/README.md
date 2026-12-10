# Chapter 2 synthetic dataset — mixed deterministic and stochastic signal

This dataset contains

```math
s(k)=u(k)+v(k),
\qquad
v(k)=\frac{1}{1-0.7q^{-1}}e(k).
```

The deterministic component is a DFT-grid sinusoid and the stochastic
component is generated independently with random seed $321$.

Files:

- `data.npz` contains $u(k)$, $e(k)$, $v(k)$, and $s(k)$.
- `metadata.json` records the deterministic and stochastic parameters.
- `generate_data.py` regenerates the data.

Generate it from the repository root:

```text
python datasets/ch02/synthetic/mixed-deterministic-stochastic/generate_data.py
```
