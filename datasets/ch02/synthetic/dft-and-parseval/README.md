# Chapter 2 synthetic dataset — DFT and Parseval

This deterministic finite record is used by Simulation 03 to verify the
normalized finite Fourier transform, the inverse DFT, and Parseval's relation.

The record has $N=256$ samples and contains three components on DFT-grid
frequencies:

```math
u(k)
=
\cos\left(\frac{2\pi(17)k}{N}\right)
+
0.6\sin\left(\frac{2\pi(61)k}{N}\right)
+
0.3\cos\left(\frac{2\pi(89)k}{N}+0.2\right).
```

Files:

- `data.npz` contains the record and its component signals.
- `metadata.json` records the parameters.
- `generate_data.py` regenerates the record.

Generate it from the repository root with:

```text
python datasets/ch02/synthetic/dft-and-parseval/generate_data.py
```
