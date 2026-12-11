# Simulation 01 — Model Simulation

This experiment implements Section 3.1 and equations (3.1)–(3.3).

For a selected input $u^*(t)$, generate the clean response, the filtered
disturbance, and the measured response:

```math
y^*(t)=G(q)u^*(t),
\qquad
v^*(t)=H(q)e^*(t),
\qquad
y^*_{\mathrm{measured}}(t)=y^*(t)+v^*(t).
```

The runner creates a four-panel figure showing these signals separately and
writes a numerical decomposition check to `results.json`. The test verifies
reproducibility, linear filtering, and the measured-output decomposition.

## Reproduce

From the repository root:

```bash
python datasets/ch03/synthetic/model-simulation/generate_data.py
python chapters/03-simulation-prediction-control/simulations/01-model-simulation/run_experiment.py
python chapters/03-simulation-prediction-control/simulations/01-model-simulation/test_experiment.py
```

The reusable dataset is stored in
`datasets/ch03/synthetic/model-simulation/`.
