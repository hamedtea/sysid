# Simulation 05 - Table 6.1 Spectral-Analysis Windows

This experiment compares the Bartlett, Parzen, and Hamming windows listed in
Table 6.1 of Ljung (1999). The same Example 6.1-style input-output record and
the same window parameter $\gamma=50$ are used for all three estimates.

The lag windows are:

~~~math
w_{\gamma}^{\mathrm{Bartlett}}(\tau)=1-\frac{|\tau|}{\gamma},
~~~

~~~math
w_{\gamma}^{\mathrm{Parzen}}(\tau)=
\begin{cases}
1-6r^2+6r^3, & 0\le r\le\frac12,\\
2(1-r)^3, & \frac12<r\le1,\\
0, & r>1,
\end{cases}
~~~

and

~~~math
w_{\gamma}^{\mathrm{Hamming}}(\tau)
=0.54+0.46\cos\left(\frac{\pi\tau}{\gamma}\right),
\qquad |\tau|\le\gamma.
~~~

All windows are zero outside $|\tau|\le\gamma$. The comparison makes the
bias-variance and sidelobe differences visible on the same record.

## Outputs

- `spectral-analysis-window-comparison.png`: window shapes, amplitudes, phases,
  and magnitude RMSE;
- `results.json`: numerical comparison for every window.

## Reproduce

~~~bash
python datasets/ch06/synthetic/spectral-analysis-window-comparison/generate_data.py
python chapters/06-nonparametric-time-and-frequency-domain-methods/simulations/05-spectral-analysis-window-comparison/run_experiment.py
python chapters/06-nonparametric-time-and-frequency-domain-methods/simulations/05-spectral-analysis-window-comparison/test_experiment.py
~~~

