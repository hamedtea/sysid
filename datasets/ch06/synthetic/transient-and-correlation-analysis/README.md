# Section 6.1 Dataset - Transient and Correlation Analysis

This dataset uses the Example 6.1 system to compare pulse, step, and
white-noise input experiments from Section 6.1.

~~~math
y(t)-1.55y(t-1)+0.70y(t-2)
=u(t-1)+0.50u(t-2)+e(t).
~~~

The pulse and step records contain 300 samples. The white-noise record contains
2000 retained samples after a 200-sample burn-in. The disturbance variance is
one. `data.npz` contains clean and noisy pulse/step outputs and the white-input
record used for cross-correlation.

Generate it from the `sysid/` repository root:

~~~bash
python datasets/ch06/synthetic/transient-and-correlation-analysis/generate_data.py
~~~

