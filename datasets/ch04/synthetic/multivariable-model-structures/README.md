# Dataset 05 — Multivariable Model Structures

This dataset contains a two-output, one-input ARX model:

~~~math
y(t)=-A_1y(t-1)+B_1u(t-1)+e(t).
~~~

The same record supports matrix regression, one-step prediction, state-space
controllability and observability checks, and a block-Hankel rank calculation.

Generate it from the sysid/ repository root with:

~~~bash
python datasets/ch04/synthetic/multivariable-model-structures/generate_data.py
~~~
