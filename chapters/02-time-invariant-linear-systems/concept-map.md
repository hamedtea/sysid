# Chapter 2 Concept Map

This diagram follows the main development of Chapter 2 in the 1999 edition
of Ljung's *System Identification: Theory for the User*.

```mermaid
---
config:
  flowchart:
    htmlLabels: true
    wrappingWidth: 220
    minNodeWidth: 220
    padding: 18
    nodeSpacing: 35
    rankSpacing: 55
---
flowchart TD
    A["Impulse response<br/>g(k)<br/>(2.1)-(2.6)"]
    B["Shift operator<br/>G(q), H(q)<br/>(2.15)-(2.20)"]
    C["Disturbed model<br/>y(t)=G(q)u(t)<br/>+ H(q)e(t)<br/>(2.20), (2.97)"]
    D["Frequency response<br/>G(e^{iω})<br/>(2.32)-(2.36)"]
    E["Finite Fourier transform<br/>and DFT<br/>(2.37)-(2.42)"]
    F["Periodogram<br/>and Parseval<br/>(2.43)-(2.44)"]
    G["Quasi-stationarity<br/>and covariance<br/>(2.58)-(2.62)"]
    H["Spectrum<br/>and cross-spectrum<br/>(2.63)-(2.65)"]
    I["Filtering theorem<br/>Φ_s=|G|²Φ_w<br/>(2.78)-(2.80)"]
    J["Spectral factorization<br/>and ARMA<br/>(2.84)-(2.87)"]
    K["Ergodicity<br/>one realization<br/>(2.88)-(2.89)"]
    L["Multivariable systems<br/>matrix spectra<br/>(2.90)-(2.96)"]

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

    classDef concept fill:#f8fafc,stroke:#334155,stroke-width:1px,font-size:14px;
    class A,B,C,D,E,F,G,H,I,J,K,L concept;
```

## How to read the map

- The path from $g(k)$ to $G(q)$ develops the time-domain system model.
- The path from $G(q)$ to $G(e^{\mathrm{i}\omega})$ develops sinusoidal and
  frequency-domain behavior.
- The path from covariance to spectrum develops the stochastic description.
- The filtering theorem connects system dynamics to signal spectra.
- Spectral factorization, ARMA models, ergodicity, and multivariable systems
  are extensions of the same core representation.
