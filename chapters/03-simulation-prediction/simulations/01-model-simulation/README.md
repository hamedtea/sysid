# Simulation 01 — Model Simulation

This experiment implements Section 3.1 and equations (3.1)–(3.3).

For a selected input $u^*(t)$, generate the clean response, the filtered
disturbance, and the measured response:

```math
y^*(t)=G(q)u^*(t),
\qquad
v^*(t)=H(q)e^*(t),
\qquad
y^*_{\mathrm{measured}}(t)=y^*(t)+v^*(t).
```

The figure should show all three signals separately. Tests should verify
reproducibility, linear filtering, and the measured-output decomposition.
