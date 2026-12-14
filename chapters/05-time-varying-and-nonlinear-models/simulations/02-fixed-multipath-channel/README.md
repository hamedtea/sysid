# Experiment 02 — Fixed Multipath Channel

This experiment reuses the known UWB tag signal from Experiment 01 and passes
it through a fixed three-path channel before it reaches the anchor.

## Channel model

The continuous-time channel is

~~~math
h(\tau)
=
\sum_{\ell=0}^{L-1}
\alpha_\ell e^{\mathrm{i}\phi_\ell}
\delta(\tau-\tau_\ell).
~~~

The received signal is

~~~math
r(t)
=
\sum_{\ell=0}^{L-1}
\alpha_\ell e^{\mathrm{i}\phi_\ell}
s(t-\tau_\ell)+n(t).
~~~

For this first channel experiment, no noise is added and the path parameters
are fixed:

~~~math
\begin{aligned}
h(\tau)
&=\delta(\tau)
+0.55e^{\mathrm{i}0.8\pi}\delta(\tau-3.5\ \mathrm{ns})\\
&\quad
+0.30e^{-\mathrm{i}0.4\pi}\delta(\tau-7\ \mathrm{ns}).
\end{aligned}
~~~

At the sampling rate from Experiment 01, the delays are rounded to samples
$0$, $56$, and $112$. Therefore, the discrete-time channel is

~~~math
\begin{aligned}
h[n]
&=\delta[n]
+0.55e^{\mathrm{i}0.8\pi}\delta[n-56]\\
&\quad
+0.30e^{-\mathrm{i}0.4\pi}\delta[n-112].
\end{aligned}
~~~

The anchor signal is

~~~math
r[n]=(h*s)[n].
~~~

## Run

Run Experiment 01 first, then execute:

~~~bash
python3 run_experiment.py
~~~

The script creates:

~~~text
data.npz
results.json
figures/fixed-multipath-channel.png
~~~

## Figure

[Open the fixed multipath channel figure](figures/fixed-multipath-channel.png)

![Fixed multipath channel](figures/fixed-multipath-channel.png)

## Figure interpretation

1. The first panel shows the three fixed channel paths.
2. The second panel compares the tag input with the signal received at the
   anchor during the first $45$ ns.
3. The third panel shows the complete received envelope.
4. The fourth panel shows the magnitude and phase of the fixed channel
   frequency response.

The delayed copies are the first channel-estimation target. The next stage
will add receiver noise and estimate the channel from the anchor correlator
output.
