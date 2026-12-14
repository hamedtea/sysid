# Dataset 03 — Innovations and Kalman Filter

This dataset implements

~~~math
x(t+1)=A x(t)+B u(t)+w(t),
\qquad
y(t)=C x(t)+v(t).
~~~

The process-noise covariance, measurement-noise covariance, and cross
covariance are stored with the data. The runner independently solves the
stationary Riccati equation and computes the Kalman gain.

Generate it from the sysid/ repository root with:

~~~bash
python datasets/ch04/synthetic/innovations-and-kalman-filter/generate_data.py
~~~
