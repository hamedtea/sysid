# Chapter 3 Dataset — Inverse Filter and Innovation

This dataset supports Simulation 02 and equations (3.4)--(3.11).

It contains one innovation record passed through two noise filters:

- `v_minimum_phase`: a stable, inversely stable disturbance;
- `e_recovered_minimum_phase`: its causal inverse-filter recovery;
- `v_nonminimum_phase`: a stable disturbance with a zero outside the unit
  circle;
- `e_recovered_nonminimum_phase`: the unstable causal inverse result.

Generate it with:

```bash
python datasets/ch03/synthetic/inverse-filter-and-innovation/generate_data.py
```

The non-minimum-phase record is intentionally shorter than the common model
record so that the unstable inverse can be visualized without floating-point
overflow.
