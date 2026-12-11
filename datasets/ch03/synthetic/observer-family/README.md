# Chapter 3 Dataset — Observer Family

This dataset supports Simulation 05 and equations (3.35)--(3.45).

It contains the deterministic-model output and measurement-noise record,
together with:

- `y_convolution`: finite-record convolution observer;
- `y_recursive`: recursive observer using measured output;
- `rho_values`: the values used in $W(q)=1-\rho q^{-1}$;
- `y_w_family`: one observer-family estimate for each value of `rho`.

Generate it with:

```bash
python datasets/ch03/synthetic/observer-family/generate_data.py
```

The same measured record is used for every observer so that the comparison
isolates observer sensitivity and initial-condition effects.
