# Chapter 4 — Models of Linear Time-Invariant Systems

This chapter is based exclusively on Chapter 4 of Lennart Ljung,
*System Identification: Theory for the User*, 2nd edition, Prentice Hall,
1999.

The chapter explains how a linear time-invariant system is represented by a
model, how a set of models is parameterized, how the associated predictor is
constructed, and when the parameters are identifiable.

## Central idea

A model description has the form

~~~math
y(t)=G(q,\theta)u(t)+H(q,\theta)e(t).
~~~

The corresponding one-step predictor is

~~~math
\widehat y(t\mid t-1,\theta)
=H^{-1}(q,\theta)G(q,\theta)u(t)
+\left[1-H^{-1}(q,\theta)\right]y(t).
~~~

Chapter 4 studies different parameterizations of $G$ and $H$, including
transfer-function models, state-space models, physical models, innovations
forms, and multivariable matrix-fraction descriptions.

## Learning objectives

After completing this chapter, you should be able to:

- distinguish a model, a model set, and a model structure;
- write ARX, ARMAX, ARARX, ARARMAX, OE, and Box–Jenkins models;
- derive the predictor filters from $G(q,\theta)$ and $H(q,\theta)$;
- recognize when a predictor is a linear regression or a pseudolinear
  regression;
- convert a continuous-time state-space model to discrete time using exact
  zero-order-hold sampling;
- compare exact sampling with the Euler approximation;
- explain physical parameterization and black-box parameterization;
- formulate state-space process and measurement noise models;
- explain the steady-state Kalman gain and innovations representation;
- distinguish global identifiability from local identifiability;
- use predictor-filter gradients and a Gram matrix to test local
  identifiability;
- understand common polynomial factors and nonunique representations;
- describe multivariable ARX and matrix-fraction descriptions;
- relate controllability, observability, Hankel rank, and canonical forms.

## Chapter organization

### Section 4.1 — Linear models and sets of linear models

This section defines complete probabilistic models, predictor models, model
sets, and parameterized model structures. The predictor representation is
important because it remains meaningful even when a full probability-density
model is not specified.

### Section 4.2 — A family of transfer-function models

This section develops the main black-box input-output structures:

- equation-error and ARX models;
- linear regressions;
- ARMAX, ARARX, and ARARMAX models;
- pseudolinear regressions;
- output-error models;
- Box–Jenkins models;
- the general polynomial family;
- continuous-time black-box models;
- multivariable matrix-fraction descriptions.

### Section 4.3 — State-space models

This section introduces physical continuous-time models, exact sampling,
DC-motor modeling, discrete-time state-space models, process and measurement
noise, the steady-state Kalman filter, innovations forms, directly
parameterized innovations forms, companion forms, and time-varying predictors.

### Section 4.4 — Distributed-parameter models

The heated-rod example shows how a linear partial differential equation can be
approximated by a finite-dimensional state-space model or treated directly in
the frequency domain.

### Sections 4.5–4.6 — Model structures and identifiability

These sections formalize stable predictor models, differentiable model
structures, model equality, global identifiability, local identifiability,
common polynomial factors, and canonical parameterizations.

### Appendix 4A — Multivariable identifiability

The appendix introduces matrix fraction descriptions, left coprimeness,
canonical state-space structures, observability indexes, block Hankel matrices,
and overlapping model structures.

## Concept map

The main dependencies are shown in [concept-map.md](concept-map.md).

The chapter can be read as the following chain:

~~~math
\text{model set}
\longrightarrow
\text{model structure}
\longrightarrow
\text{predictor filters}
\longrightarrow
\text{state-space or transfer-function realization}
\longrightarrow
\text{identifiability}.
~~~

## Repository resources

- [Equation map](equation-map.md)
- [Concept map](concept-map.md)
- [Glossary](glossary.md)
- [Synthetic-data guide](synthetic-data-guide.md)
- [Simulation results summary](results-summary.md)
- [Assignment folder](assignment/)
- [Simulation overview](simulations/README.md)

## Implemented simulations

The repository contains five focused experiments:

| Experiment | Chapter 4 focus | Main equations |
|---|---|---|
| [01 — Model structures and predictors](simulations/01-model-structures-and-predictors/README.md) | ARX, ARMAX, OE, and Box–Jenkins predictors | (4.4)–(4.45) |
| [02 — Physical state-space sampling](simulations/02-physical-state-space-sampling/README.md) | Exact zero-order hold versus Euler sampling | (4.59)–(4.79) |
| [03 — Innovations and Kalman filter](simulations/03-innovations-and-kalman-filter/README.md) | Riccati equation, Kalman gain, and innovations | (4.81)–(4.96) |
| [04 — Identifiability](simulations/04-identifiability/README.md) | Predictor gradients and common-factor ambiguity | (4.106)–(4.142) |
| [05 — Multivariable model structures](simulations/05-multivariable-model-structures/README.md) | MIMO ARX, matrix fractions, and Hankel rank | (4.49)–(4.58), Appendix 4A |

The distributed-parameter heated-rod example is documented as an optional
extension in the synthetic-data guide. The five core simulations keep the
chapter computationally focused while still covering the principal ideas.

## Data organization

Reusable data are stored outside the experiment folders:

~~~text
datasets/ch04/
└── synthetic/
    ├── model-structures-and-predictors/
    ├── physical-state-space-sampling/
    ├── innovations-and-kalman-filter/
    ├── identifiability/
    └── multivariable-model-structures/
~~~

Each dataset contains a generator, a compressed NumPy archive, metadata, and a
short README. Every experiment stores its figure and machine-readable
results.json next to the executable code.

## Reproduce the simulations

Run these commands from the sysid/ repository root:

~~~bash
python datasets/ch04/synthetic/model-structures-and-predictors/generate_data.py
python chapters/04-models-of-linear-time-invariant-systems/simulations/01-model-structures-and-predictors/run_experiment.py
python chapters/04-models-of-linear-time-invariant-systems/simulations/01-model-structures-and-predictors/test_experiment.py
~~~

The same pattern applies to simulations 02–05. The simulation overview gives
the complete command list.

## Study order

1. Read the glossary and equation map.
2. Study equations (4.4)–(4.6) and the transfer-function family in Section
   4.2.
3. Run Simulation 01 and compare the predictor filters.
4. Study state-space sampling and run Simulation 02.
5. Study the Kalman and innovations equations and run Simulation 03.
6. Study model structures and identifiability and run Simulation 04.
7. Finish with multivariable structures and Appendix 4A through Simulation 05.
8. Add selected LaTeX solutions inside assignment/.

## Reference

Ljung, L. (1999). *System Identification: Theory for the User*. Second
edition. Prentice Hall.
