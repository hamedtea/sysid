# Section 6.5 Dataset - Disturbance Spectrum and Coherency

This dataset uses the Example 6.1 system, a PRBS input, and unit-variance white
equation noise $e(t)$. Because the noise enters the difference equation, the
additive output disturbance is

~~~math
v(t)=A^{-1}(q)e(t),
\qquad
\Phi_v(\omega)=|A(e^{\mathrm{i}\omega})|^{-2}.
~~~

The known output disturbance is retained so that the residual spectrum and
coherency estimates can be checked against the correct filtered reference.

Generate it from the `sysid/` repository root:

~~~bash
python datasets/ch06/synthetic/disturbance-spectrum-and-coherency/generate_data.py
~~~

