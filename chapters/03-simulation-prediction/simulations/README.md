# Chapter 3 Simulations

The current simulation scope covers Sections 3.1–3.3 of Ljung (1999). The
experiments are deliberately organized around the predictor filter and the
innovation rather than around separate examples for every equation.

The data-generation rules are documented in
[synthetic-data-guide.md](../synthetic-data-guide.md).

## Experiments

1. [Model simulation](01-model-simulation/) — equations (3.1)–(3.3)
2. [Inverse filter and innovation recovery](02-inverse-filter-and-innovation/) —
   equations (3.4)–(3.11)
3. [One-step prediction](03-one-step-prediction/) — equations (3.12)–(3.25)
4. [k-step prediction](04-k-step-prediction/) — equations (3.26)–(3.34)
5. [Family of observers and predictors](05-observer-family/) — equations
   (3.35)–(3.45)

Each completed experiment contains:

```text
README.md
run_experiment.py
test_experiment.py
figures/
results.json
```

The shared numerical helpers are in `common.py`. Reusable data belong in
`datasets/ch03/`, not inside the simulation folders. The prediction tests
explicitly verify that no future output samples are used.

## Run all datasets

From the repository root, generate the five reusable datasets with:

```bash
python datasets/ch03/synthetic/model-simulation/generate_data.py
python datasets/ch03/synthetic/inverse-filter-and-innovation/generate_data.py
python datasets/ch03/synthetic/one-step-prediction/generate_data.py
python datasets/ch03/synthetic/k-step-prediction/generate_data.py
python datasets/ch03/synthetic/observer-family/generate_data.py
```

Then run the corresponding `run_experiment.py` files in the five experiment
folders. Each runner writes a figure and `results.json` in its simulation
folder.

Section 3.4 control experiments are deferred until the prediction and observer
blocks have been verified.
