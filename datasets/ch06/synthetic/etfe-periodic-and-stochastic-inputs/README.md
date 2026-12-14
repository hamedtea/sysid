# Section 6.3 Dataset - Periodic and Stochastic Inputs

This dataset uses the Example 6.1 system with two inputs of equal record
length: a repeated seven-bit PRBS and an independent binary stochastic input.
The record length is eight PRBS periods, $8(2^7-1)=1016$ samples.

The periodic record illustrates that the ETFE is defined primarily at excited
harmonic frequencies. The stochastic record excites nearly every DFT bin.

Generate it from the `sysid/` repository root:

~~~bash
python datasets/ch06/synthetic/etfe-periodic-and-stochastic-inputs/generate_data.py
~~~

