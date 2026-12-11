# Simulation 05 — Family of Observers and Predictors

This experiment implements Section 3.3 and equations (3.35)–(3.45).

Start with the deterministic model

```math
y^D(t)=G(q)u(t),
```

and compare a convolution observer with a recursive observer. Then vary a
stable filter $W(q)$ in the predictor family

```math
\widehat y(t\mid t-k)
=\left[1-W(q)\right]y(t)+W(q)G(q)u(t).
```

The experiment should show the trade-off between decay of initial-condition
errors and attenuation of measurement noise. The measurement-error spectrum
should agree with

```math
\Phi_{\varepsilon}(\omega)
=\left|W(e^{\mathrm{i}\omega})\right|^2\Phi_v(\omega).
```

The runner compares the convolution and recursive observers, then evaluates
the family $W(q)=1-\rho q^{-1}$ for several values of $\rho$.

## Reproduce

From the repository root:

```bash
python datasets/ch03/synthetic/observer-family/generate_data.py
python chapters/03-simulation-prediction-control/simulations/05-observer-family/run_experiment.py
python chapters/03-simulation-prediction-control/simulations/05-observer-family/test_experiment.py
```

The reusable dataset is stored in
`datasets/ch03/synthetic/observer-family/`.
