# Simulation 04 — k-Step Prediction

This experiment implements equations (3.26)–(3.34), with emphasis on the
$k$-step predictor in equation (3.31).

Evaluate prediction horizons $k=1,2,5,10$ for the same simulated system. Plot
prediction error variance and compare the error with the future innovations
that cannot be known at time $t$.

The current implementation uses the scalar model and verifies the future-
innovation identity directly. Tests check the expected increase of uncertainty
as the horizon increases.

## Reproduce

From the repository root:

```bash
python datasets/ch03/synthetic/k-step-prediction/generate_data.py
python chapters/03-simulation-prediction-control/simulations/04-k-step-prediction/run_experiment.py
python chapters/03-simulation-prediction-control/simulations/04-k-step-prediction/test_experiment.py
```

The reusable dataset is stored in
`datasets/ch03/synthetic/k-step-prediction/`.
