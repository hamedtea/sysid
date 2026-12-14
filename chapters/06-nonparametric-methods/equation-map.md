# Chapter 6 Equation Map

The notation below follows Chapter 6 of Ljung (1999). The chapter assumes
open-loop operation, so the input and disturbance are independent.

## 1. Input-output model and transient experiments

The basic disturbed input-output relation is equation (6.1):

~~~math
y(t)=G_0(q)u(t)+v(t).
~~~

For a pulse input of amplitude $a$, equations (6.2)-(6.4) give

~~~math
u(t)=a\delta(t),
\qquad
y(t)=a g_0(t)+v(t),
\qquad
\widehat g_0(t)=\frac{y(t)}{a}.
~~~

For a step input, equations (6.5)-(6.6) use differences of consecutive output
samples to recover an impulse-response coefficient:

~~~math
y(t)=a\sum_{k=0}^{t}g_0(k)+v(t),
\qquad
\widehat g_0(t)=\frac{y(t)-y(t-1)}{a}.
~~~

For a quasi-stationary input, the cross-correlation satisfies equations
(6.7)-(6.11):

~~~math
R_{yu}(\tau)=\sum_k g_0(k)R_u(\tau-k),
~~~

and white input reduces this to a scaled impulse response,

~~~math
R_u(\tau)=\lambda_u\delta(\tau)
\quad\Longrightarrow\quad
g_0(\tau)=\frac{R_{yu}(\tau)}{\lambda_u}.
~~~

## 2. Sine-wave frequency-response analysis

For $u(t)=a\cos(\omega t)$, equations (6.12)-(6.14) give

~~~math
y(t)=a\left|G_0(e^{\mathrm{i}\omega})\right|
\cos\left(\omega t+\varphi\right)+v(t)+\text{transient},
\qquad
\varphi=\arg G_0(e^{\mathrm{i}\omega}).
~~~

The cosine and sine correlations in (6.15)-(6.18) estimate amplitude and phase
even when the output contains noise. Equation (6.23) connects this method with
the Fourier ratio at the input frequency.

## 3. ETFE

The finite Fourier transforms in (6.19) and (2.37) are

~~~math
Y_N(\omega)=\frac{1}{\sqrt N}\sum_{t=1}^{N}y(t)e^{-\mathrm{i}\omega t},
\qquad
U_N(\omega)=\frac{1}{\sqrt N}\sum_{t=1}^{N}u(t)e^{-\mathrm{i}\omega t}.
~~~

The empirical transfer-function estimate in (6.24) and (6.81) is

~~~math
\widehat G_N(e^{\mathrm{i}\omega})
=\frac{Y_N(\omega)}{U_N(\omega)},
\qquad U_N(\omega)\ne0.
~~~

For real records, the negative-frequency values are conjugates of the positive
frequency values, as stated in (6.25).

## 4. ETFE properties

Writing $V_N(\omega)$ for the finite Fourier transform of the disturbance,

~~~math
\widehat G_N(e^{\mathrm{i}\omega})
=G_0(e^{\mathrm{i}\omega})
+\frac{V_N(\omega)}{U_N(\omega)}.
~~~

Under the assumptions of Lemma 6.1, the estimate is asymptotically unbiased,
but its variance is controlled by the noise-to-input ratio

~~~math
\operatorname{Var}\widehat G_N(e^{\mathrm{i}\omega})
\approx
\frac{\Phi_v(\omega)}{|U_N(\omega)|^2}.
~~~

For periodic inputs whose period divides $N$, the ETFE is defined at a fixed
set of excited frequencies and its variance decreases with $N$. For stochastic
inputs, more frequencies become available, but the variance at a given
frequency need not decrease.

## 5. Spectral-analysis smoothing

The key regularity assumption in (6.38) is that $G_0(e^{\mathrm{i}\omega})$ is
smooth in frequency. The smoothed estimate in (6.46) is

~~~math
\widehat G_\gamma(e^{\mathrm{i}\omega})
=
\frac{\displaystyle\int
W_\gamma(\epsilon-\omega)
Y_N(\epsilon)U_N^*(\epsilon)\,d\epsilon}
{\displaystyle\int
W_\gamma(\epsilon-\omega)
|U_N(\epsilon)|^2\,d\epsilon}.
~~~

The corresponding smoothed input spectrum and output-input cross-spectrum are
equations (6.48) and (6.50):

~~~math
\widehat\Phi_u(\omega)=\int W_\gamma(\epsilon-\omega)|U_N(\epsilon)|^2d\epsilon,
~~~

~~~math
\widehat\Phi_{yu}(\omega)=\int
W_\gamma(\epsilon-\omega)Y_N(\epsilon)U_N^*(\epsilon)d\epsilon,
\qquad
\widehat G_\gamma=\frac{\widehat\Phi_{yu}}{\widehat\Phi_u}.
~~~

Using the equivalent lag-window form in (6.52)-(6.55), the repository computes

~~~math
\widehat\Phi_u(\omega)
=\sum_{\tau=-\gamma}^{\gamma}
w_\gamma(\tau)\widehat R_u(\tau)e^{-\mathrm{i}\omega\tau},
~~~

and the analogous formula for $\widehat\Phi_{yu}$. The Parzen lag window used
in Example 6.1 is

~~~math
w_\gamma(\tau)=
\begin{cases}
1-6r^2+6r^3, & 0\le r\le\frac12,\\
2(1-r)^3, & \frac12<r\le1,\\
0, & r>1,
\end{cases}
\qquad r=\frac{|\tau|}{\gamma}.
~~~

For comparison, the Bartlett and Hamming lag windows from Table 6.1 are

~~~math
w_{\gamma}^{\mathrm{Bartlett}}(\tau)
=1-\frac{|\tau|}{\gamma},
\qquad |\tau|\le\gamma,
~~~

~~~math
w_{\gamma}^{\mathrm{Hamming}}(\tau)
=\alpha+(1-\alpha)\cos\left(\frac{\pi\tau}{\gamma}\right),
\qquad \alpha=0.54,
\qquad |\tau|\le\gamma.
~~~

All three windows are zero outside $|\tau|\le\gamma$. The repository compares
them on the same Example 6.1 record in Simulation 05.

The bias and variance formulas (6.58)-(6.60) show the trade-off: small
$\gamma$ gives a wider frequency window and lower variance, while large
$\gamma$ gives a narrower window and lower smoothing bias.

## 6. Example 6.1

The simulated system in equation (6.67) is

~~~math
y(t)-1.55y(t-1)+0.70y(t-2)
=u(t-1)+0.50u(t-2)+e(t),
~~~

with unit-variance white noise and a PRBS input over 1000 samples. Its transfer
function is

~~~math
G_0(q)=
\frac{q^{-1}+0.5q^{-2}}
{1-1.55q^{-1}+0.70q^{-2}}.
~~~

The experiment compares the raw ETFE with Parzen-smoothed estimates for
$\gamma=10,50,200$, reproducing the method illustrated in Figures 6.2-6.4.

## 7. Disturbance spectrum and coherency

For an estimated transfer function, equation (6.76) forms residuals:

~~~math
\widehat v(t)=y(t)-\widehat G(q)u(t).
~~~

The residual spectrum estimate is given by (6.77)-(6.78). The coherency in
(6.79) is a frequency-dependent correlation coefficient, and equation (6.80)
relates it to the disturbance spectrum:

~~~math
\left|\widehat R_{yu}(\omega)\right|^2
=
\frac{|\widehat\Phi_{yu}(\omega)|^2}
{\widehat\Phi_y(\omega)\widehat\Phi_u(\omega)},
\qquad
\widehat\Phi_v(\omega)
=\widehat\Phi_y(\omega)
\left[1-\left|\widehat R_{yu}(\omega)\right|^2\right].
~~~

For Example 6.1, the equation noise is white but the additive output
disturbance is $v(t)=A^{-1}(q)e(t)$. Thus its theoretical spectrum is

~~~math
\Phi_v(\omega)=|A(e^{\mathrm{i}\omega})|^{-2},
\qquad
A(q)=1-1.55q^{-1}+0.70q^{-2}.
~~~

