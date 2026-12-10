# Chapter 2 Concept Map

This diagram follows the main development of Chapter 2 in the 1999 edition
of Ljung's *System Identification: Theory for the User*.

```mermaid
%%{init: {
  "fontSize": 18,
  "flowchart": {
    "minNodeWidth": 240,
    "wrappingWidth": 220,
    "padding": 18,
    "nodeSpacing": 40,
    "rankSpacing": 60,
    "curve": "linear"
  }
}}%%
flowchart TD
    A["Impulse response<br/>g(k)"]
    B["Shift operator and transfer functions<br/>G(q), H(q)"]
    C["Disturbed system model<br/>y(t)=G(q)u(t)+H(q)e(t)"]
    D["Frequency response<br/>G(e^{iω})"]
    E["Finite Fourier transform and DFT"]
    F["Periodogram and Parseval"]
    G["Quasi-stationarity and covariance"]
    H["Spectrum and cross-spectrum"]
    I["Filtering theorem"]
    J["Spectral factorization and ARMA"]
    K["Ergodicity: one realization"]
    L["Multivariable systems"]

    A --> B
    B --> C
    B --> D
    D --> E
    E --> F
    C --> G
    G --> H
    C --> I
    H --> I
    I --> J
    F --> K
    I --> L
```

## How to read the map

- The path from $g(k)$ to $G(q)$ develops the time-domain system model.
- The path from $G(q)$ to $G(e^{\mathrm{i}\omega})$ develops sinusoidal and
  frequency-domain behavior.
- The path from covariance to spectrum develops the stochastic description.
- The filtering theorem connects system dynamics to signal spectra.
- Spectral factorization, ARMA models, ergodicity, and multivariable systems
  extend the same core representation.
