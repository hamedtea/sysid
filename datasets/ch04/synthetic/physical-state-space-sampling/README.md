# Dataset 02 — Physical State-Space Sampling

This dataset uses the continuous-time model

~~~math
\dot x(t)=F x(t)+G u(t),
\qquad
y(t)=C x(t).
~~~

It compares exact zero-order-hold sampling with the Euler approximation at
sampling periods $T=0.1$ and $T=0.5$.

Generate it from the sysid/ repository root with:

~~~bash
python datasets/ch04/synthetic/physical-state-space-sampling/generate_data.py
~~~
