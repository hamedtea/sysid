# Chapter 3 Dataset — Model Simulation

This dataset supports Simulation 01 and equations (3.1)--(3.3).

The archive contains the common scalar model signals:

- `u`: known input;
- `e`: white-noise innovation;
- `y_clean`: undisturbed response $G(q)u(t)$;
- `v`: filtered disturbance (H(q)e(t));
- `y`: measured output `y_clean + v`.

Generate it with:

```bash
python datasets/ch03/synthetic/model-simulation/generate_data.py
```

The generated `metadata.json` records the model, random seed, burn-in, and
sampling parameters.
