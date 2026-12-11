# Simulation 03 — One-Step Input-Output Prediction

This experiment applies the general input-output predictor to the canonical
AR(1) noise model in equations (3.12)–(3.25).

For the general model, implement

```math
\widehat y(t\mid t-1)
=H^{-1}(q)G(q)u(t)
+\left[1-H^{-1}(q)\right]y(t).
```

Verify the equivalent form in equation (3.21) and the innovation identity

```math
y(t)-\widehat y(t\mid t-1)=e(t).
```

The main test is causality: changing a future output sample must not change a
previous prediction.

## Reproduce

From the repository root:

```bash
python datasets/ch03/synthetic/one-step-prediction/generate_data.py
python chapters/03-simulation-prediction-control/simulations/03-one-step-prediction/run_experiment.py
python chapters/03-simulation-prediction-control/simulations/03-one-step-prediction/test_experiment.py
```

The reusable dataset is stored in
`datasets/ch03/synthetic/one-step-prediction/`.
