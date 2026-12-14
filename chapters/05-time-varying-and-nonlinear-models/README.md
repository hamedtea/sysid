# Chapter 5 — Models for Time-Varying and Nonlinear Systems

This chapter is based on Chapter 5 of Lennart Ljung, *System Identification:
Theory for the User*, 2nd edition, Prentice Hall, 1999. The chapter extends
the linear time-invariant model language of Chapter 4 to time-varying and
nonlinear systems.

The repository uses one running case study: a single ultra-wideband (UWB) tag
transmits a known packet to one anchor. The anchor estimates the channel and
uses the first detectable path for two-way ranging. The case study is a
standards-inspired learning model; it is not a bit-exact implementation of a
particular transceiver profile.

## Purpose

The central question is how the same physical experiment can be represented at
different levels of modeling detail:

1. a fixed linear channel;
2. a time-varying but linear propagation channel;
3. a nonlinear time-varying measurement and state model;
4. a practical packet, channel-estimation, and ranging pipeline.

The chapter connects these levels to the principal constructions in Ljung's
Chapter 5: time-varying impulse responses, nonlinear regressions,
Hammerstein models, nonlinear state-space models, predictors, and simulation
models.

## Learning objectives

After completing this chapter, you should be able to:

- distinguish a linear time-varying system from a nonlinear system;
- describe a time-varying system with a weighting function;
- linearize a nonlinear model around a nominal trajectory;
- formulate nonlinear models as regressions in known signals and parameters;
- explain the static-nonlinearity-plus-linear-dynamics structure of a
  Hammerstein model;
- write a nonlinear state-space simulation model;
- distinguish a predictor model from a simulation model;
- interpret conditional prediction and prediction errors;
- recognize the martingale-difference property of an innovation sequence;
- represent UWB multipath with a time-varying tapped-delay-line model;
- estimate a channel impulse response from a known preamble;
- distinguish LOS and NLOS first-path behavior;
- connect first-path time of arrival to two-way time of flight and range.

## Chapter organization

### Section 5.1 — Linear time-varying models

The time-varying counterpart of a convolution is a two-time weighting function.
For a causal discrete-time system,

~~~math
y(t)=\sum_{k=1}^{\infty}g(t,k)u(t-k).
~~~

The second argument describes the lag and the first argument permits the
system dynamics to change with time. A time-varying state-space model provides
an equivalent state representation. Linearization of a nonlinear model around
a trajectory produces a local model of this type.

### Section 5.2 — Nonlinear models as regressions

Nonlinear systems can often be written as

~~~math
y(t)=g\bigl(\varphi(t),\theta\bigr)+e(t),
~~~

where the regressor contains measured inputs, past outputs, and other known
signals. The Hammerstein construction first applies a static nonlinearity to
the input and then passes the result through linear dynamics:

~~~math
u(t)\;\xrightarrow{\;f(\cdot)\;}\;v(t)
\;\xrightarrow{\;G(q)\;}\;y(t).
~~~

### Section 5.3 — Nonlinear state-space models

A general simulation model is

~~~math
x(t+1)=f\bigl(x(t),u(t),w(t),\theta\bigr),
\qquad
y(t)=h\bigl(x(t),u(t),v(t),\theta\bigr).
~~~

This form is natural for UWB motion, clock dynamics, multipath evolution,
receiver saturation, and nonlinear time-of-arrival detection.

### Section 5.4 — Formal characterization

This section separates the model used to generate a trajectory from the model
used to predict the next observation. In predictor notation,

~~~math
\widehat y(t\mid t-1,\theta)
=
\mathbb E_\theta\!\left[y(t)\mid Z_{t-1}\right],
\qquad
\varepsilon(t,\theta)=y(t)-\widehat y(t\mid t-1,\theta).
~~~

The conditioning data $Z_{t-1}$ contain the available past inputs and outputs.
At the true parameter, a correctly specified innovation has zero conditional
mean given the past.

### Section 5.5 — Summary

Chapter 5 provides the modeling hierarchy used by the experiments in this
folder. We begin with a known UWB waveform and fixed multipath, then add
noise, movement, clock uncertainty, and nonlinear receiver effects.

## Central concept map

The Chapter 5 theory map—from time-varying models through nonlinear
predictors and simulation models—is shown in
[concept-map.md](concept-map.md).

The scenario and its equations are collected in
[basic-scenario.md](basic-scenario.md). Definitions are collected in
[glossary.md](glossary.md).

## Principal equations

### Time-varying linear channel

~~~math
r_k(t)=\int h_k(t,\tau)s_k(t-\tau)\,d\tau+n_k(t).
~~~

Here $h_k(t,\tau)$ may change from packet to packet or during a packet. For a
fixed channel, the same equation reduces to ordinary convolution.

### Nonlinear state-space model

~~~math
x_{k+1}=f(x_k,u_k,w_k,\theta),
\qquad
y_k=h(x_k,u_k,v_k,\theta).
~~~

The UWB state can contain tag position and velocity, clock offset and drift,
path delays, path gains, and receiver parameters.

### Channel estimation and first-path detection

~~~math
z_k=S_kh_k+v_k,
\qquad
\widehat h_k
=
\left(S_k^{\mathsf H}S_k+\lambda I\right)^{-1}S_k^{\mathsf H}z_k,
~~~

~~~math
\widehat d_{\mathrm{first}}
=
\min\left\{d:\lvert\widehat h_k[d]\rvert>\gamma\right\}.
~~~

The threshold rule is deliberately simple. A practical receiver may use a
noise estimate, a search-back rule, a leading-edge detector, or a full
correlator/first-path algorithm.

## Simulations

The experiments use a common structure: the script creates or reuses data,
saves numerical arrays in data.npz, writes a short results.json summary,
and stores figures in a local figures/ directory.

### Completed experiments

- [01 — UWB input signal](simulations/01-uwb-input-signal/README.md): a known
  complex-baseband preamble and pulse-shaped waveform.
- [02 — Fixed multipath channel](simulations/02-fixed-multipath-channel/README.md):
  a three-path linear channel.
- [03 — 32-tap LOS/NLOS channel](simulations/03-32-tap-los-nlos-channel/README.md):
  direct-path and delayed-first-path cases, including a configurable focused
  plot.

The focused result is
[first-arrival-focus.png](simulations/03-32-tap-los-nlos-channel/figures/first-arrival-focus.png).

### Planned extensions

- 04 — noisy channel impulse-response estimation;
- 05 — single-sided and double-sided two-way ranging;
- 06 — time-varying channel with tag motion and Doppler;
- 07 — nonlinear predictor for delayed channel and clock states.

## Reproducibility

From the experiment directory, run:

~~~bash
python3 run_experiment.py
~~~

For the focused LOS/NLOS plot, the focus interval can be changed directly:

~~~bash
python3 run_experiment.py --focus-ns 12
~~~

The current experiments use a 499.2 MHz chip grid and a deterministic learning
preamble. The waveform is intended to expose the system-identification ideas;
the exact preamble, scrambling, secure-time-sequence, pulse-shape, and
timestamp conventions must be supplied by the target UWB hardware profile for
a standards-conformant implementation.

## References

- Ljung, L. (1999). *System Identification: Theory for the User*. 2nd ed.,
  Prentice Hall, Chapter 5.
- IEEE 802.15.4 enhanced-ranging UWB PHY material may be consulted when the
  learning waveform is later replaced by a hardware-specific packet format.
