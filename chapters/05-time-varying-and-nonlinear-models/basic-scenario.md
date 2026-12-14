# Chapter 5 Basic Scenario — One UWB Tag and One Anchor

This document defines the common simulation scenario for Chapter 5. A single
UWB tag transmits a known packet and a single anchor receives it. The anchor
estimates the channel impulse response, detects the first path, and combines
timestamps for two-way ranging.

The scenario is intentionally layered. We first use a fixed linear channel,
then introduce time variation, and finally include the nonlinear geometry,
clock, and receiver effects that make the full problem a nonlinear
time-varying system.

## 1. Physical setup

The tag and anchor are located in a factory or other indoor area. The tag has
position $\mathbf p_{T,k}$ and velocity $\mathbf v_{T,k}$ at packet index $k$.
The anchor position $\mathbf p_A$ is known. The transmitted waveform is known
to the anchor because it contains a prescribed preamble or training sequence.

The learning model assumes one-dimensional delay resolution first. A later
extension can include the two-dimensional or three-dimensional positions of
the tag and anchor.

## 2. Known UWB input waveform

Let $c_n$ be the known preamble symbols and let $p_{\mathrm{UWB}}(t)$ be the
baseband pulse. A simple packet model is

~~~math
s_k(t)=
\sum_{n=0}^{N_{\mathrm{pre}}-1}
c_n\,p_{\mathrm{UWB}}(t-nT_c),
\qquad
c_n\in\{-1,+1\},
~~~

where $T_c$ is the chip interval. In the current learning experiments,
$T_c=1/(499.2\,\mathrm{MHz})$ and the pulse is generated at a higher
simulation sampling rate. The particular deterministic sequence is a
simulation input, not a normative packet definition.

The anchor stores the same sequence locally and uses it as a matched-filter or
correlator reference.

## 3. Geometry, delay, and clock state

The tag-to-anchor displacement and distance are

~~~math
\mathbf r_k=\mathbf p_{T,k}-\mathbf p_A,
\qquad
d_k=\lVert\mathbf r_k\rVert_2,
\qquad
\mathbf e_k=\frac{\mathbf r_k}{d_k}.
~~~

The nominal line-of-sight propagation delay is

~~~math
\tau_{0,k}=\frac{d_k}{c}+b_k,
~~~

where $c$ is the speed of light and $b_k$ is the relative tag-anchor clock
offset expressed in seconds. The clock drift is $\dot b_k$.

A simple motion and clock model is

~~~math
\mathbf p_{T,k+1}
=
\mathbf p_{T,k}+T_f\mathbf v_{T,k}
+\frac{1}{2}T_f^2\mathbf a_{T,k},
~~~

~~~math
\mathbf v_{T,k+1}
=
\mathbf v_{T,k}+T_f\mathbf a_{T,k},
~~~

~~~math
b_{k+1}=b_k+T_f\dot b_k+w^b_k,
\qquad
\dot b_{k+1}=\dot b_k+w^{\dot b}_k.
~~~

Here $T_f$ is the packet-to-packet interval. The acceleration and clock terms
can be deterministic inputs, random disturbances, or estimated states.

## 4. Time-varying multipath channel

With $L$ resolvable paths, use the time-varying tapped-delay-line model

~~~math
h_k(t,\tau)
=
\sum_{\ell=0}^{L-1}
\alpha_{\ell,k}
\exp\!\left(\mathrm{i}2\pi\nu_{\ell,k}t+\mathrm{i}\phi_{\ell,k}\right)
\delta\!\left(\tau-\tau_{\ell,k}\right).
~~~

The path parameters are:

- $\tau_{\ell,k}$: path delay;
- $\alpha_{\ell,k}$: nonnegative path amplitude;
- $\phi_{\ell,k}$: path phase;
- $\nu_{\ell,k}$: path Doppler frequency.

For a moving tag, a first-order Doppler approximation for path $\ell$ is

~~~math
\nu_{\ell,k}
\approx
-\frac{1}{\lambda_c}
\mathbf v_{T,k}^{\mathsf T}\mathbf e_{\ell,k},
~~~

where $\lambda_c$ is the carrier wavelength and $\mathbf e_{\ell,k}$ is the
path direction. Even if the propagation relation is linear in $s_k(t)$ for a
fixed trajectory, the delays and Dopplers depend nonlinearly on the unknown
geometry and motion.

The received signal at the anchor is

~~~math
r_k(t)
=
\int h_k(t,\tau)s_k(t-\tau)\,d\tau+n_k(t),
~~~

where $n_k(t)$ is receiver noise. For a fixed channel, $h_k(t,\tau)$ does not
depend on $t$ and this becomes an ordinary linear time-invariant convolution.

## 5. Anchor correlator and channel estimate

The anchor correlates the received signal with shifted versions of the known
preamble. One generic correlator output is

~~~math
z_{k,m}
=
\int r_k(t)s_k^*(t-m\Delta_\tau)\,dt,
~~~

where $\Delta_\tau$ is the channel-delay grid. Collecting the correlation
outputs gives the linear inverse problem

~~~math
\mathbf z_k=\mathbf S_k\mathbf h_k+\mathbf v_k.
~~~

Here $\mathbf S_k$ is known from the transmitted preamble and receiver pulse,
$\mathbf h_k$ contains the complex channel taps, and $\mathbf v_k$ contains
noise and modeling error. A regularized least-squares estimate is

~~~math
\widehat{\mathbf h}_k
=
\left(\mathbf S_k^{\mathsf H}\mathbf S_k+\lambda I\right)^{-1}
\mathbf S_k^{\mathsf H}\mathbf z_k,
\qquad
\lambda>0.
~~~

A simple first-path detector is

~~~math
\widehat d_{\mathrm{first},k}
=
\min\left\{d:\lvert\widehat h_k[d]\rvert>\gamma_k\right\},
~~~

where $\gamma_k$ is selected from the estimated noise floor. For LOS, the
first active tap is expected near the geometric direct-path delay. For NLOS,
the direct path can be absent and the first active tap is a reflected path.

## 6. Two-way ranging

Let the tag and anchor exchange timestamped messages. In an idealized
single-sided exchange, the tag measures a round-trip time $R_T$ and the anchor
reports its turnaround delay $D_A$. The propagation-time estimate is

~~~math
\widehat\tau_{\mathrm{SS}}
=
\frac{R_T-D_A}{2},
\qquad
\widehat d_{\mathrm{SS}}=c\widehat\tau_{\mathrm{SS}}.
~~~

Clock offset and clock skew make the single-sided formula sensitive to the
turnaround interval. A conventional double-sided exchange reduces that
sensitivity. With round-trip times $R_1,R_2$ and reply delays $D_1,D_2$,

~~~math
\widehat\tau_{\mathrm{DS}}
=
\frac{R_1R_2-D_1D_2}
{R_1+R_2+D_1+D_2},
\qquad
\widehat d_{\mathrm{DS}}=c\widehat\tau_{\mathrm{DS}}.
~~~

The exact timestamp fields and clock-rate correction depend on the selected
UWB PHY/MAC profile. The equations above are the ideal timing layer used for
the system-identification experiments.

## 7. Modeling hierarchy

The same scenario can be simulated at four levels.

### Level 1 — Fixed linear channel

~~~math
r[n]=(h*s)[n]+v[n].
~~~

The taps are constant. This is the model used by the fixed multipath
experiments.

### Level 2 — Linear time-varying channel

~~~math
r_k[n]=\sum_m h_k[n,m]s_k[n-m]+v_k[n].
~~~

The channel is still linear in the transmitted samples, but its delays,
phases, and gains can change with packet index or within a packet.

### Level 3 — Nonlinear time-varying system

~~~math
x_{k+1}=f(x_k,u_k,w_k,\theta),
\qquad
y_k=h(x_k,u_k,v_k,\theta).
~~~

The nonlinearities enter through distance, inverse distance, delay
interpolation, Doppler, clock conversion, first-path thresholding, and possible
receiver saturation.

### Level 4 — Predictor model

~~~math
\widehat y_k
=
\mathbb E_\theta\!\left[y_k\mid Z_{k-1}\right],
\qquad
\varepsilon_k=y_k-\widehat y_k.
~~~

This is the level used when the goal is prediction or online tracking rather
than merely generating a waveform.

## 8. Current and next experiments

The current repository contains:

1. a known UWB input signal;
2. a fixed three-path channel;
3. 32-bin LOS and NLOS channels with a focused first-arrival plot.

The next useful additions are noisy channel estimation, single-sided and
double-sided ranging, and a moving-tag simulation with time-varying taps. The
same generated waveform should be reused in all experiments so that changes in
the output can be attributed to the channel or estimator.
