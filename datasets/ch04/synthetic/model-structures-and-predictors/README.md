# Dataset 01 — Model Structures and Predictors

This dataset implements the scalar Box–Jenkins-type description

~~~math
y(t)=G(q)u(t)+H(q)e(t),
\qquad
G(q)=\frac{B(q)}{F(q)},
\qquad
H(q)=\frac{C(q)}{D(q)}.
~~~

The same input and innovation realization is evaluated with ARX, ARMAX, OE,
and Box–Jenkins predictor structures. The record contains 1600 retained
samples after a burn-in period of 200 samples.

Generate it from the sysid/ repository root with:

~~~bash
python datasets/ch04/synthetic/model-structures-and-predictors/generate_data.py
~~~
