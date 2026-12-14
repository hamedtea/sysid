# Simulation 02 — Physical State-Space Sampling

This experiment implements equations (4.59)–(4.79). A normalized
DC-motor-style model is sampled under a zero-order hold:

~~~math
A_d=e^{FT},
\qquad
B_d=\int_0^T e^{F\tau}G\,d\tau.
~~~

The exact matrices are compared with the Euler approximation

~~~math
A_d^{\mathrm{Euler}}=I+FT,
\qquad
B_d^{\mathrm{Euler}}=GT.
~~~

Two sampling periods are used. The experiment shows that Euler discretization
can be adequate at a small sampling period but introduce visible error when
the sampling period is increased.

## Outputs

- exact and Euler trajectories for $T=0.1$;
- exact and Euler trajectories for $T=0.5$;
- absolute discretization-error trajectories;
- RMSE comparison for both sampling periods.

## Reproduce

From the sysid/ repository root:

~~~bash
python datasets/ch04/synthetic/physical-state-space-sampling/generate_data.py
python chapters/04-models-of-linear-time-invariant-systems/simulations/02-physical-state-space-sampling/run_experiment.py
python chapters/04-models-of-linear-time-invariant-systems/simulations/02-physical-state-space-sampling/test_experiment.py
~~~
