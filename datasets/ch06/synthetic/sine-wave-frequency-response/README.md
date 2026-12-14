# Section 6.2 Dataset - Sine-Wave Frequency Response

This dataset applies cosine inputs to the Example 6.1 system at
$\omega=0.10,0.30,0.60,1.00,1.40$ rad/sample. Each record contains 1200
retained samples after a 200-sample burn-in and unit-variance white noise.

The input-output equation is

~~~math
y(t)-1.55y(t-1)+0.70y(t-2)
=u(t-1)+0.50u(t-2)+e(t).
~~~

Generate it from the `sysid/` repository root:

~~~bash
python datasets/ch06/synthetic/sine-wave-frequency-response/generate_data.py
~~~

