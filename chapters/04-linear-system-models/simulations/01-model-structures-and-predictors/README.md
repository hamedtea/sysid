# Simulation 01 — Model Structures and Predictors

This experiment compares the predictor filters associated with ARX, ARMAX,
OE, and Box–Jenkins structures in equations (4.7)–(4.45).

For Ljung's general family,

~~~math
G(q)=\frac{B(q)}{A(q)F(q)},
\qquad
H(q)=\frac{C(q)}{A(q)D(q)}.
~~~

The predictor is

~~~math
\widehat y(t\mid t-1)
=\frac{D(q)B(q)}{C(q)F(q)}u(t)
+\left[1-\frac{A(q)D(q)}{C(q)}\right]y(t).
~~~

The generated record is a true Box–Jenkins model. The Box–Jenkins predictor
therefore provides the reference case, while the ARX, ARMAX, and OE
structures show the consequences of different factorizations.

## Outputs

- time-domain comparison of measured output and four predictors;
- prediction-error variance for each structure;
- reference innovation versus the Box–Jenkins prediction error;
- frequency responses of the candidate input-output models.

## Reproduce

From the sysid/ repository root:

~~~bash
python datasets/ch04/synthetic/model-structures-and-predictors/generate_data.py
python chapters/04-models-of-linear-time-invariant-systems/simulations/01-model-structures-and-predictors/run_experiment.py
python chapters/04-models-of-linear-time-invariant-systems/simulations/01-model-structures-and-predictors/test_experiment.py
~~~

The first 100 retained samples are excluded from error summaries to avoid
transients caused by not retaining the pre-record history.
