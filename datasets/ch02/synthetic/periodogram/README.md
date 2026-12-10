# Chapter 2 synthetic dataset — periodogram

This deterministic dataset is used by Simulation 04 to illustrate equation
(2.43) and the spectral lines of finite sinusoids and periodic signals.

The dataset contains:

- a DFT-grid sinusoid with $N=512$ and bin $r=20$;
- a periodic signal with period $N_0=16$, repeated exactly $32$ times.

Files:

- `data.npz` contains both records and the periodic pattern.
- `metadata.json` records the parameters.
- `generate_data.py` regenerates the data.

Generate it from the repository root:

```text
python datasets/ch02/synthetic/periodogram/generate_data.py
```
