# Dataset 04 — Identifiability

This dataset contains a frequency grid and two OE parameterizations:

1. an identifiable numerator-denominator representation;
2. a representation with a deliberate common factor.

The experiment evaluates the predictor-filter gradient

~~~math
\Psi(z,\theta)=\frac{\partial W(z,\theta)}{\partial\theta}
~~~

and the Gram matrix from Problem 4G.4:

~~~math
\Gamma_1(\theta)
=\frac{1}{2\pi}\int_{-\pi}^{\pi}
\Psi(e^{\mathrm{i}\omega},\theta)
\Psi^*(e^{\mathrm{i}\omega},\theta)\,d\omega.
~~~

Generate it from the sysid/ repository root with:

~~~bash
python datasets/ch04/synthetic/identifiability/generate_data.py
~~~
