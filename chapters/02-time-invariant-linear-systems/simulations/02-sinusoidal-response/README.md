# Simulation 02 — Sinusoidal Response

This experiment verifies the sinusoidal-response results in equations
(2.32)--(2.36) of Ljung (1999). A sinusoidal input is applied to a known
stable discrete-time system, and the measured gain and phase are compared
with the theoretical frequency response.

## Objectives

The experiment checks that:

1. a sinusoidal input remains sinusoidal after a stable LTI system reaches
   steady state;
2. the output amplitude is multiplied by
   $\lvert G(e^{\mathrm{i}\omega_0})\rvert$;
3. the output phase is shifted by
   $\arg G(e^{\mathrm{i}\omega_0})$;
4. the ratio of the output and input DFT coefficients estimates the
   frequency response;
5. choosing a DFT-grid frequency prevents spectral leakage.

## Model

The synthetic system is

```math
G(q)=\frac{0.8q^{-1}}{1-0.6q^{-1}},
\qquad
y(k)=0.6y(k-1)+0.8u(k-1).
```

The input is

```math
u(k)=A\cos(\omega_0 k+\phi_u),
\qquad
\omega_0=\frac{2\pi r}{N}.
```

The experiment uses

```math
A=1,\qquad \phi_u=0,\qquad N=2048,\qquad r=64.
```

Consequently,

```math
\omega_0=\frac{\pi}{16}
\approx 0.19635\ \mathrm{rad/sample}.
```

For this system, the theoretical frequency response is

```math
G(e^{\mathrm{i}\omega})
=
\frac{0.8e^{-\mathrm{i}\omega}}
     {1-0.6e^{-\mathrm{i}\omega}}.
```

The predicted steady-state output is

```math
y_{\mathrm{ss}}(k)
=
A \lvert G(e^{\mathrm{i}\omega_0}) \rvert
\cos\left(
\omega_0 k+\phi_u+\arg G(e^{\mathrm{i}\omega_0})
\right).
```

The numerical frequency-response estimate is calculated at the selected
DFT bin:

```math
\widehat G_N(e^{\mathrm{i}\omega_0})
=
\frac{Y_N(\omega_0)}{U_N(\omega_0)}.
```

## Data and code separation

The source record is stored separately in
`datasets/ch02/synthetic/sinusoidal-response/`. The experiment script loads
that record, performs the analysis, and saves only the figure and results in
this folder.

## Run the experiment

From the repository root:

```text
python datasets/ch02/synthetic/sinusoidal-response/generate_data.py
python chapters/02-time-invariant-linear-systems/simulations/02-sinusoidal-response/run_experiment.py
python chapters/02-time-invariant-linear-systems/simulations/02-sinusoidal-response/test_experiment.py
```

The first command regenerates the deterministic source dataset. The second
command creates the figure and `results.json`. The third command runs the
independent verification tests.

## Results

The figure contains:

1. the input, simulated output, and theoretical steady-state output;
2. the theoretical gain curve;
3. the theoretical phase curve;
4. the input and output DFT magnitudes, with $\omega_0$ marked.

![Sinusoidal response experiment](figures/sinusoidal-response.png)

The numerical results are recorded in
[results.json](results.json). The source data and its metadata are described
in the [dataset README](../../../../datasets/ch02/synthetic/sinusoidal-response/README.md).

## Relation to Chapter 2

| Experiment step | Theory |
|---|---|
| Define the frequency response | Equation (2.32) |
| Apply a sinusoidal input | Equation (2.33) |
| Relate output amplitude to gain | Equation (2.34) |
| Relate output phase to system phase | Equations (2.35)--(2.36) |

## Reproducibility

The experiment is deterministic. The dataset uses a 200-sample burn-in to
remove the transient caused by the zero initial state. No random numbers or
noise are used.
