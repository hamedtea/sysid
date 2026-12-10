# Chapter 2 synthetic dataset — spectral factorization and ARMA

This dataset contains a realization of

```math
v(k)-0.6v(k-1)=e(k)+0.4e(k-1),
\qquad
\operatorname{var}(e(k))=0.25.
```

Files:

- `data.npz` contains $e(k)$ and $v(k)$.
- `metadata.json` records $A(q)$, $C(q)$, and $H(q)$.
- `generate_data.py` regenerates the record with the same seed.

Generate it from the repository root:

```text
python datasets/ch02/synthetic/spectral-factorization-arma/generate_data.py
```
