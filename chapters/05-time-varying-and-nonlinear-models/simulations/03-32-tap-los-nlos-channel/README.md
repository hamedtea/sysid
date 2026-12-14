# Experiment 03 — 32-tap LOS and NLOS channels

This experiment reuses the UWB tag signal from Experiment 01 and compares two
fixed tapped-delay-line channels:

1. a LOS channel with an active direct-path tap at delay index zero;
2. an NLOS channel with no energy in the first four delay bins and a later
   reflected path as its first active tap.

The two cases use the same transmitted waveform and the same 32-bin delay grid.

## Channel model

The discrete-time channel is

$$
h[n]=\sum_{d=0}^{31}h_d\,\delta[n-dD],
$$

where $D$ is the number of fast-time samples in one delay bin. Here one delay
bin is one UWB chip period, so

$$
D=\frac{f_s}{499.2\ \mathrm{MHz}}=32.
$$

The received anchor signal is

$$
r[n]=(h*s)[n].
$$

For the LOS channel,

$$
h_0\ne0.
$$

For the NLOS channel,

$$
h_0=h_1=h_2=h_3=0,
\qquad h_4\ne0.
$$

The vector still has 32 delay bins in both cases. The NLOS channel therefore
has a 32-bin observation window but no direct line-of-sight path.

## Run

Run Experiment 01 first, then execute:

```bash
python3 run_experiment.py
```

The script creates:

```text
data.npz
results.json
figures/32-tap-los-nlos-channel.png
figures/first-arrival-focus.png
```

The focused figure zooms into the first-arrival region, where the direct LOS
path and the delayed NLOS first path can be compared without the full record
compressing the important detail. The default focus window is 20 ns. Change it
from the command line when needed:

```bash
python3 run_experiment.py --focus-ns 12
```

## Figure interpretation

- The first row shows the LOS and NLOS channel impulse responses.
- The second row shows the complex-baseband envelope at the anchor.
- The third row shows the different frequency-selective responses.

The LOS case contains an arrival at zero delay. The NLOS case begins with a
delayed reflected arrival, so a first-path detector must not assume that the
first delay bin contains energy.

The next step is to add receiver noise and estimate both channel responses from
the anchor correlator output.
