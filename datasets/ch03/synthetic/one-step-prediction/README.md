# Chapter 3 Dataset — One-Step Prediction

This dataset supports Simulation 03 and equations (3.12)--(3.25).

In addition to `u`, `e`, `y_clean`, `v`, and `y`, the archive contains:

- `y_hat_one_step`: the reference predictor from equation (3.20);
- `prediction_error_one_step`: `y - y_hat_one_step`.

Generate it with:

```bash
python datasets/ch03/synthetic/one-step-prediction/generate_data.py
```

The innovation identity is tested after the first retained sample, where the
finite-record predictor has all required past data.
