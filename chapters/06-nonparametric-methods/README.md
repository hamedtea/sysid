# Chapter 6 - Nonparametric Time- and Frequency-Domain Methods

This chapter is based on Chapter 6 of Lennart Ljung's *System Identification:
Theory for the User*, 2nd edition, Prentice Hall, 1999.

The chapter estimates linear time-invariant input-output behavior directly
from data, without first selecting a finite-dimensional parametric model. The
main object is the transfer function $G(q)$ in the open-loop relation

~~~math
y(t)=G_0(q)u(t)+v(t).
~~~

Here $u(t)$ is the measured input, $y(t)$ is the measured output, and $v(t)$
is an additive disturbance independent of the input in the open-loop setting.

## Learning objectives

After studying this chapter, you should be able to:

- estimate impulse responses from pulse, step, and correlation experiments;
- interpret sine-wave tests through gain and phase;
- compute the empirical transfer-function estimate (ETFE);
- explain why the raw ETFE is asymptotically unbiased but can have large
  variance;
- use Parzen and other windows to smooth frequency-domain estimates;
- understand the bias-variance role of the window parameter $\gamma$;
- estimate the disturbance spectrum from residuals;
- interpret the coherency spectrum between input and output;
- distinguish periodic-input behavior from stochastic-input behavior;
- recognize why open-loop operation is important for these nonparametric
  methods.

## Chapter organization

### Section 6.1 - Transient-response and correlation analysis

Pulse and step experiments reveal impulse-response information directly. For
stationary inputs, cross-correlation with the output gives a convolution of the
input autocorrelation and the impulse response. White-noise input makes this
convolution especially simple.

### Section 6.2 - Frequency-response analysis

Sine-wave inputs identify the gain and phase of $G_0(e^{\mathrm{i}\omega})$.
Correlation with sine and cosine functions separates the periodic response from
the disturbance.

### Section 6.3 - Fourier analysis

The ETFE is formed as the ratio of finite Fourier transforms:

~~~math
\widehat G_N(e^{\mathrm{i}\omega})
=\frac{Y_N(\omega)}{U_N(\omega)}.
~~~

It is a direct, model-free estimate, but its variance generally does not vanish
for a stochastic input because each frequency is estimated almost separately.

### Section 6.4 - Spectral analysis

The ETFE is smoothed over neighboring frequencies using a window. This uses the
assumption that the true transfer function is smooth and trades variance for
bias. Example 6.1 demonstrates this trade-off with Parzen windows.

### Section 6.5 - Estimating the disturbance spectrum

After estimating $G_0$, the residual signal is used to estimate the disturbance
spectrum. The coherency spectrum measures how strongly input and output are
related at each frequency.

## Repository resources

- [Equation map](equation-map.md)
- [Concept map](concept-map.md)
- [Glossary](glossary.md)
- [Synthetic-data guide](synthetic-data-guide.md)
- [Simulation results summary](results-summary.md)
- [Assignment folder](assignment/)
- [Simulation overview](simulations/README.md)

## Implemented simulations

The simulations use the Example 6.1 system to cover the sections of the
chapter:

| Experiment | Focus | Main equations |
|---|---|---|
| [01 - Example 6.1 input-output signals](simulations/01-example-6-1-input-output-signals/README.md) | PRBS input, noisy output, ETFE, and Parzen-smoothed transfer estimates | (6.24), (6.46), (6.55), (6.67), (6.81)-(6.82) |
| [02 - Transient and correlation analysis](simulations/02-transient-and-correlation-analysis/README.md) | Pulse, step, and white-noise correlation estimates | (6.2)-(6.11) |
| [03 - Sine-wave frequency response](simulations/03-sine-wave-frequency-response/README.md) | Gain and phase from noisy sine tests | (6.12)-(6.23) |
| [04 - Periodic and stochastic ETFE inputs](simulations/04-etfe-periodic-and-stochastic-inputs/README.md) | Excited bins and raw ETFE variability | (6.24)-(6.37) |
| [05 - Table 6.1 window comparison](simulations/05-spectral-analysis-window-comparison/README.md) | Bartlett, Parzen, and Hamming spectral windows | (6.38)-(6.66), Table 6.1 |
| [06 - Disturbance spectrum and coherency](simulations/06-disturbance-spectrum-and-coherency/README.md) | Residual spectrum and input-output coherency | (6.72)-(6.83) |

The book does not publish the exact PRBS phase or noise realization used for
its printed figures. The repository therefore uses a documented deterministic
PRBS and noise seed. The code reproduces the experiment and the qualitative
effect of $\gamma=10,50,200$, but the numerical record is not claimed to be the
book's hidden record.

## Data organization

Reusable data are stored outside the experiment folder:

~~~text
datasets/ch06/
└── synthetic/
    ├── example-6-1-input-output-signals/
    ├── transient-and-correlation-analysis/
    ├── sine-wave-frequency-response/
    ├── etfe-periodic-and-stochastic-inputs/
    ├── spectral-analysis-window-comparison/
    └── disturbance-spectrum-and-coherency/
~~~

Each dataset contains a generator, `data.npz`, metadata, and a short README.
Each experiment stores its figure and a machine-readable `results.json`.

## Reproduce the simulation

Run these commands from the `sysid/` repository root:

~~~bash
python datasets/ch06/synthetic/example-6-1-input-output-signals/generate_data.py
python chapters/06-nonparametric-time-and-frequency-domain-methods/simulations/01-example-6-1-input-output-signals/run_experiment.py
python chapters/06-nonparametric-time-and-frequency-domain-methods/simulations/01-example-6-1-input-output-signals/test_experiment.py
~~~

## Reference

Ljung, L. (1999). *System Identification: Theory for the User*. Second
edition. Prentice Hall. Chapter 6, Example 6.1.

