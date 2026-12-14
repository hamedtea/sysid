# Chapter 6 Concept Map

The diagram follows the dependency structure of Chapter 6. The displayed
simulation focuses on the ETFE and spectral-smoothing branch.

~~~mermaid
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
    A["Open-loop input-output data"]
    B["Transient and correlation analysis"]
    C["Sine-wave frequency response"]
    D["ETFE: periodic or stochastic"]
    E["Table 6.1 spectral windows"]
    F["Disturbance spectrum and coherency"]

    A --> B
    A --> C
    A --> D
    C --> D
    D --> E
    E --> F
~~~

The progression is:

~~~math
\text{input-output record}
\longrightarrow
\text{Fourier transforms}
\longrightarrow
\text{ETFE}
\longrightarrow
\text{windowed spectra}
\longrightarrow
\text{transfer and disturbance estimates}.
~~~

