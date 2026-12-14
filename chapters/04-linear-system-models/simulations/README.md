# Chapter 4 Simulations

These experiments implement the main computational ideas in Chapter 4 of
Ljung (1999). They use reusable datasets stored under datasets/ch04/.

The numerical outcomes are collected in the chapter's
[results summary](../results-summary.md).

## Experiments

| Folder | Focus | Equations |
|---|---|---|
| 01-model-structures-and-predictors | ARX, ARMAX, OE, and Box–Jenkins predictor filters | (4.4)–(4.45) |
| 02-physical-state-space-sampling | Exact zero-order-hold and Euler discretization | (4.59)–(4.79) |
| 03-innovations-and-kalman-filter | Riccati equation, Kalman gain, and innovations | (4.81)–(4.96) |
| 04-identifiability | Local identifiability and common polynomial factors | (4.106)–(4.142) |
| 05-multivariable-model-structures | MIMO ARX regression and state-space rank tests | (4.49)–(4.58), Appendix 4A |

Every experiment contains:

~~~text
README.md
run_experiment.py
test_experiment.py
figures/
results.json
~~~

Every dataset contains:

~~~text
README.md
generate_data.py
data.npz
metadata.json
~~~

## Reproduce all experiments

From the sysid/ repository root, run each generator, runner, and test in
order:

~~~bash
python datasets/ch04/synthetic/model-structures-and-predictors/generate_data.py
python chapters/04-models-of-linear-time-invariant-systems/simulations/01-model-structures-and-predictors/run_experiment.py
python chapters/04-models-of-linear-time-invariant-systems/simulations/01-model-structures-and-predictors/test_experiment.py

python datasets/ch04/synthetic/physical-state-space-sampling/generate_data.py
python chapters/04-models-of-linear-time-invariant-systems/simulations/02-physical-state-space-sampling/run_experiment.py
python chapters/04-models-of-linear-time-invariant-systems/simulations/02-physical-state-space-sampling/test_experiment.py

python datasets/ch04/synthetic/innovations-and-kalman-filter/generate_data.py
python chapters/04-models-of-linear-time-invariant-systems/simulations/03-innovations-and-kalman-filter/run_experiment.py
python chapters/04-models-of-linear-time-invariant-systems/simulations/03-innovations-and-kalman-filter/test_experiment.py

python datasets/ch04/synthetic/identifiability/generate_data.py
python chapters/04-models-of-linear-time-invariant-systems/simulations/04-identifiability/run_experiment.py
python chapters/04-models-of-linear-time-invariant-systems/simulations/04-identifiability/test_experiment.py

python datasets/ch04/synthetic/multivariable-model-structures/generate_data.py
python chapters/04-models-of-linear-time-invariant-systems/simulations/05-multivariable-model-structures/run_experiment.py
python chapters/04-models-of-linear-time-invariant-systems/simulations/05-multivariable-model-structures/test_experiment.py
~~~

The tests check equations and structural properties, not just whether a plot
was produced.
