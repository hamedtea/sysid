# Chapter 6 Example 6.1 Dataset

This dataset implements the input-output experiment in Example 6.1 of
Ljung's *System Identification: Theory for the User*, 2nd edition, 1999.

The system is

~~~math
y(t)-1.55y(t-1)+0.70y(t-2)
=u(t-1)+0.50u(t-2)+e(t),
~~~

where $e(t)$ is white noise with variance one. The record contains 1000
retained samples. A 200-sample burn-in is generated and discarded so that the
initial zero state has negligible influence on the retained record.

The book specifies a PRBS input but does not publish the exact register phase
or the noise realization. The generator therefore uses a documented
seven-bit maximal-length PRBS with levels $-1$ and $+1$, together with a fixed
noise seed. The resulting experiment reproduces the method and the
input-output behavior of Example 6.1, but is not claimed to be the exact
unpublished record used for the printed figures.

## Files

- `generate_data.py` generates the record.
- `data.npz` contains $u(t)$, $y(t)$, and $e(t)$.
- `metadata.json` records the equation, seed, PRBS convention, and burn-in.

## Reproduce

From the `sysid/` repository root:

~~~bash
python datasets/ch06/synthetic/example-6-1-input-output-signals/generate_data.py
~~~

