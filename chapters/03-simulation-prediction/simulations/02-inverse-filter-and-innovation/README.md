# Simulation 02 — Inverse Filter and Innovation Recovery

This experiment implements equations (3.4)–(3.11), with emphasis on
equation (3.6):

```math
v(t)=H(q)e(t),
\qquad
e(t)=H^{-1}(q)v(t).
```

Use one stable, inversely stable noise filter and one stable but non-inversely
stable filter. Compare the recovered innovation with the true white-noise
sequence and show the effect of an unstable inverse.

The dataset metadata must record the poles and zeros of both filters.
