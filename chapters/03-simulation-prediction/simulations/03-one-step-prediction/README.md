# Simulation 03 — One-Step Input-Output Prediction

This experiment combines the MA(1), AR(1), and input-output examples in
equations (3.12)–(3.25).

For the general model, implement

```math
\widehat y(t\mid t-1)
=H^{-1}(q)G(q)u(t)
+\left[1-H^{-1}(q)\right]y(t).
```

Verify the equivalent form in equation (3.21) and the innovation identity

```math
y(t)-\widehat y(t\mid t-1)=e(t).
```

The main test is causality: changing a future output sample must not change a
previous prediction.
