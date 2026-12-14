# Experiment 01 — UWB Tag Input Signal

This experiment generates the known synchronization signal transmitted by a
single UWB tag. It is the input signal for the later tag-to-anchor channel and
two-way-ranging simulations.

## Model

The signal is represented at complex baseband as

~~~math
s(t)=
\sum_{n=0}^{N_{\mathrm{pre}}-1}
c_n\,p(t-nT_c),
~~~

where $c_n\in\{-1,+1\}$ is a deterministic known pilot sequence and $p(t)$ is
a unit-peak derivative-of-Gaussian UWB pulse.

The simulation uses a chip rate of $499.2$ MHz, giving

~~~math
T_c=\frac{1}{499.2\times 10^6}\ \mathrm{s}.
~~~

The code is a standards-inspired baseband approximation. It is not a
bit-exact IEEE 802.15.4 preamble. The exact preamble code, pulse, PRF, SFD,
and optional STS must later be replaced with the configuration of the chosen
tag and anchor.

## Run

From this directory, run:

~~~bash
python3 run_experiment.py
~~~

The script creates:

~~~text
data.npz
results.json
figures/uwb-input-signal.png
~~~

## Figure

[Open the generated UWB input figure](figures/uwb-input-signal.png)

![UWB input signal](figures/uwb-input-signal.png)

## Figure interpretation

1. The first panel shows the known chip sequence used by the anchor for
   correlation.
2. The second panel shows the short bipolar UWB pulses on the chip grid.
3. The third panel shows the normalized two-sided complex-baseband spectrum.

The next experiment passes this signal through a fixed multipath channel and
generates the anchor's correlator/CIR output.
