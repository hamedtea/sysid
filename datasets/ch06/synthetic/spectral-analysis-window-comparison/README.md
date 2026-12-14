# Section 6.4 Dataset - Table 6.1 Window Comparison

This dataset is an Example 6.1-style PRBS experiment with 1000 retained samples
and unit-variance white noise. It is used to compare the Bartlett, Parzen, and
Hamming lag windows from Table 6.1 at $\gamma=50$.

Generate it from the `sysid/` repository root:

~~~bash
python datasets/ch06/synthetic/spectral-analysis-window-comparison/generate_data.py
~~~

