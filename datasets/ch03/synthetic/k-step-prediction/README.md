# Chapter 3 Dataset — k-Step Prediction

This dataset supports Simulation 04 and equations (3.26)--(3.34).

The common model record is accompanied by predictions and errors for horizons
$k=1,2,5,10$. For each horizon `h`, the archive contains:

- `y_target_h<h>`;
- `y_hat_h<h>`;
- `prediction_error_h<h>`;
- `future_innovation_error_h<h>`.

Generate it with:

```bash
python datasets/ch03/synthetic/k-step-prediction/generate_data.py
```

For the AR(1) noise model, the error is exactly the contribution of the
innovations that occur after the prediction time.
