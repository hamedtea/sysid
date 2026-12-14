# Simulation 05 — Multivariable Model Structures

This experiment implements the multivariable ARX and matrix-polynomial ideas
in equations (4.49)–(4.58) and Appendix 4A.

The model has two outputs and one input:

~~~math
y(t)=-A_1y(t-1)+B_1u(t-1)+e(t).
~~~

Writing the regression vector as

~~~math
\varphi(t)=
\begin{bmatrix}
-y_1(t-1) & -y_2(t-1) & u(t-1)
\end{bmatrix}^{\mathsf T},
~~~

gives the matrix regression

~~~math
y(t)=\Theta\varphi(t)+e(t),
\qquad
\Theta=\begin{bmatrix}A_1 & B_1\end{bmatrix}.
~~~

The runner estimates $\Theta$ by least squares and checks the ranks of the
controllability, observability, and block-Hankel matrices.

## Outputs

- measured and predicted trajectories for both output channels;
- true and estimated matrix coefficients;
- residual sequences;
- singular values of a block-Hankel matrix.

## Reproduce

From the sysid/ repository root:

~~~bash
python datasets/ch04/synthetic/multivariable-model-structures/generate_data.py
python chapters/04-models-of-linear-time-invariant-systems/simulations/05-multivariable-model-structures/run_experiment.py
python chapters/04-models-of-linear-time-invariant-systems/simulations/05-multivariable-model-structures/test_experiment.py
~~~
