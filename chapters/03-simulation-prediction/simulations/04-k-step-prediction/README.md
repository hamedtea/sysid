# Simulation 04 — k-Step Prediction

This experiment implements equations (3.26)–(3.34), with emphasis on the
$k$-step predictor in equation (3.31).

Evaluate prediction horizons $k=1,2,5,10$ for the same simulated system. Plot
prediction error variance and compare the error with the future innovations
that cannot be known at time $t$.

A small two-channel example should verify the matrix extension in equation
(3.34). Tests must check causality and the expected increase of uncertainty as
the horizon increases.
