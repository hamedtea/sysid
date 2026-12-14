# Chapter 4 Synthetic-Data Guide

The Chapter 4 datasets are designed to make the model structures and
identifiability claims testable. Every generator records the coefficients,
random seed, record length, sampling period, and burn-in policy in
metadata.json.

## Data contract

Each archive contains numerical arrays in data.npz and has a companion README.
The following conventions are used:

- time is stored in $t$ and integer sample indices in $k$;
- inputs are stored in $u$ or $u_{\mathrm{vector}}$;
- measured outputs are stored in $y$ or $y_{\mathrm{vector}}$;
- clean outputs, disturbances, innovations, and predictions use explicit
  names;
- coefficients are stored either as arrays in the archive or as JSON metadata;
- all random generation uses numpy.random.default_rng with a recorded seed;
- recursive signals are generated on a longer record and a burn-in prefix is
  discarded when initial conditions would otherwise dominate the result.

## Dataset 01 — Model structures and predictors

The true system is a Box–Jenkins-type model:

~~~math
G(q)=\frac{B(q)}{F(q)},
\qquad
H(q)=\frac{C(q)}{D(q)}.
~~~

The same record is evaluated with ARX, ARMAX, OE, and Box–Jenkins predictor
structures. This isolates the effect of the model factorization from the
random input and innovation realization.

## Dataset 02 — Physical state-space sampling

The continuous-time model is a normalized DC-motor-style two-state model:

~~~math
\dot x(t)=F x(t)+G u(t),
\qquad
y(t)=C x(t).
~~~

The input is held constant over each sampling interval. The dataset stores the
exact zero-order-hold and Euler matrices for two sampling periods so that the
discretization error can be reproduced without hidden numerical choices.

## Dataset 03 — Innovations and Kalman filter

The generator stores a stable state-space system, process noise, measurement
noise, and measured output:

~~~math
x(t+1)=A x(t)+B u(t)+w(t),
\qquad
y(t)=C x(t)+v(t).
~~~

The covariance matrices $Q$, $R$, and $R_{12}$ are stored in metadata. The
steady-state Riccati solution and Kalman gain are recomputed by the experiment
runner rather than treated as unexplained data.

## Dataset 04 — Identifiability

This dataset contains no random time record. It contains frequency grids and
two parameterizations:

1. an OE structure with no common numerator-denominator factor;
2. an OE structure with a deliberate common factor.

The runner computes predictor-filter gradients and the frequency-domain Gram
matrix. The distinction between a small eigenvalue and an exactly zero
eigenvalue is reported explicitly.

## Dataset 05 — Multivariable model structures

The record has a two-dimensional output and scalar input:

~~~math
y(t)=-A_1y(t-1)+B_1u(t-1)+e(t).
~~~

The common regression vector is used to estimate the matrix coefficients. The
dataset also stores the equivalent state-transition matrix and Markov
parameters for controllability, observability, and block-Hankel calculations.

## Optional distributed-parameter extension

The heated-rod section can be studied with a finite-difference discretization
of

~~~math
\frac{\partial x(t,\xi)}{\partial t}
=\kappa\frac{\partial^2x(t,\xi)}{\partial\xi^2}.
~~~

This extension should store the spatial grid, conductivity, boundary
conditions, and number of lumped states. It is intentionally not mixed into
the five core datasets because its discretization choices are part of the
experiment.

## Reproducibility checklist

Before interpreting a figure, check:

1. the generator seed;
2. the sampling period;
3. the burn-in length;
4. the coefficient convention in powers of $q^{-1}$;
5. whether the first retained sample still contains an initialization
   transient;
6. whether a result is an exact algebraic identity or a finite-record
   numerical approximation.

## Real data

Real Chapter 4 data can be added under datasets/ch04/real/ after a measured
input-output record is supplied. Recommended metadata are:

- physical units and sensor calibration;
- input and output channel names;
- sampling period and clock alignment;
- known actuator or sensor delays;
- operating point and experiment duration;
- missing-value and saturation policy.

No real dataset is fabricated by these simulations.
