# Simulation 03 — Innovations and Kalman Filter

This experiment implements equations (4.81)–(4.96). The process and
measurement noise model is

~~~math
x(t+1)=A x(t)+B u(t)+w(t),
\qquad
y(t)=C x(t)+v(t).
~~~

The steady-state Kalman gain is computed from the stationary Riccati equation.
The predictor is then written in innovations form:

~~~math
\widehat x(t+1)
=A\widehat x(t)+B u(t)
+K\left[y(t)-C\widehat x(t)\right],
~~~

~~~math
\widehat y(t\mid t-1)=C\widehat x(t).
~~~

The experiment compares this steady-state predictor with a time-varying
predictor initialized with zero covariance.

## Outputs

- measured output and steady-state/time-varying predictions;
- convergence of the time-varying Kalman gain to its stationary value;
- steady-state and time-varying innovation sequences;
- innovation autocorrelation.

## Reproduce

From the sysid/ repository root:

~~~bash
python datasets/ch04/synthetic/innovations-and-kalman-filter/generate_data.py
python chapters/04-models-of-linear-time-invariant-systems/simulations/03-innovations-and-kalman-filter/run_experiment.py
python chapters/04-models-of-linear-time-invariant-systems/simulations/03-innovations-and-kalman-filter/test_experiment.py
~~~
