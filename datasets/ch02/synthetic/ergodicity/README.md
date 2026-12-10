# Chapter 2 synthetic dataset — ergodicity

This dataset contains one long realization of the filtered-white-noise
process used by Simulation 07.

The generator uses:

- $N=16384$ retained samples;
- a burn-in of $1000$ samples;
- random seed $7$;
- $H(q)=1/(1-0.7q^{-1})$;
- white-noise variance $0.25$.

Files:

- `data.npz` contains the realization and prefix lengths.
- `metadata.json` records the theorem and model parameters.
- `generate_data.py` regenerates the same realization.

Generate it from the repository root:

```text
python datasets/ch02/synthetic/ergodicity/generate_data.py
```
