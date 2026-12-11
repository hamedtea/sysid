# Chapter 3 Concept Map

The chapter develops a path from model simulation to prediction and then to
observer design.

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
    A["Input-output model"]
    B["Simulation<br/>3.1"]
    C["Inverse filter<br/>3.6"]
    D["One-step prediction<br/>3.20–3.25"]
    E["k-step prediction<br/>3.31"]
    F["Observer family<br/>3.35–3.45"]

    A --> B
    B --> C
    C --> D
    D --> E
    A --> F
    E --> F
```

## How to read the map

- The model is first used to generate clean and disturbed output data.
- Invertibility of $H(q)$ makes the innovation recoverable from the
  disturbance.
- The inverse filter enters the one-step predictor in equation (3.20).
- The one-step prediction error is the innovation in equation (3.25).
- The same decomposition extends to the $k$-step predictor in equation
  (3.31).
- When a complete noise model is unavailable, the deterministic model in
  equation (3.35) leads to a family of observer filters.
- The filter $W(q)$ controls the trade-off between initial-condition effects
  and measurement-noise attenuation.

## Equation flow

```math
(3.1)\text{ model}
\longrightarrow
(3.6)\text{ inverse filter}
\longrightarrow
(3.20)\text{ one-step predictor}
\longrightarrow
(3.25)\text{ innovation}
\longrightarrow
(3.31)\text{ k-step predictor}
\longrightarrow
(3.42)\text{ observer family}.
```
