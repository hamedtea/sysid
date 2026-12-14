# Simulation 06 - Disturbance Spectrum and Coherency

This experiment implements Section 6.5. A Parzen-smoothed transfer estimate is
used to form the residual

~~~math
\widehat v(t)=y(t)-\widehat G(q)u(t),
~~~

then the residual spectrum and input-output coherency are estimated. In
Example 6.1, the white equation noise $e(t)$ is filtered by $A^{-1}(q)$ before
it appears as the additive output disturbance $v(t)$. Therefore the reference
spectrum is

~~~math
\Phi_v(\omega)=|A(e^{\mathrm{i}\omega})|^{-2},
~~~

not a flat unit spectrum.

The coherency is

~~~math
\left|\widehat R_{yu}(\omega)\right|^2
=\frac{|\widehat\Phi_{yu}(\omega)|^2}
{\widehat\Phi_y(\omega)\widehat\Phi_u(\omega)}.
~~~

## Outputs

- `disturbance-spectrum-and-coherency.png`: residual, spectra, and coherency;
- `results.json`: residual and spectral diagnostics.

## Reproduce

~~~bash
python datasets/ch06/synthetic/disturbance-spectrum-and-coherency/generate_data.py
python chapters/06-nonparametric-time-and-frequency-domain-methods/simulations/06-disturbance-spectrum-and-coherency/run_experiment.py
python chapters/06-nonparametric-time-and-frequency-domain-methods/simulations/06-disturbance-spectrum-and-coherency/test_experiment.py
~~~

