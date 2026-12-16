# Chapter 7 Concept Map — Parameter Estimation Methods

This map follows Sections 7.1–7.3 of Lennart Ljung's *System Identification:
Theory for the User*, 2nd edition, 1999. It connects a selected parameterized
model structure to prediction errors, the PEM criterion, and least squares.

~~~mermaid
%%{init: {
  "fontSize": 18,
  "flowchart": {
    "minNodeWidth": 240,
    "wrappingWidth": 220,
    "padding": 18,
    "nodeSpacing": 40,
    "rankSpacing": 60,
    "curve": "linear"
  }
}}%%
flowchart TD
    A["HYMN data Z^N"]
    B["Model structure M(theta)"]
    C["Predictor y-hat(t|theta)"]
    D["Prediction error epsilon(t,theta)"]
    E["PEM criterion V_N(theta)"]
    F["Estimated parameters theta-hat"]
    G["Linear regression"]
    H["Least-squares estimate"]
    I["MIMO weighted loss"]
    J["Spatial validation"]

    A --> B
    B --> C
    C --> D
    A --> D
    D --> E
    E --> F
    B --> G
    G --> H
    D --> I
    I --> E
    F --> J
    J -. "compare structures" .-> B
~~~

## Mathematical chain

The central estimation chain is

$$
Z^N
\longrightarrow
\mathcal{M}(\theta)
\longrightarrow
\widehat y(t\mid\theta)
\longrightarrow
\varepsilon(t,\theta)
\longrightarrow
V_N(\theta)
\longrightarrow
\widehat\theta_N.
$$

For HYMN, the data record contains sensor features and ground-truth positions:

$$
Z^N=\{u_1,y_1,u_2,y_2,\ldots,u_N,y_N\},
\qquad
y_k=p_{\mathrm{GT},k}.
$$

For a multivariable predictor,

$$
\widehat y_k(\theta)
=W_u(q,\theta)u_k+W_y(q,\theta)y_k.
$$

The error and criterion are

$$
\varepsilon_k(\theta)=y_k-\widehat y_k(\theta),
$$

$$
V_N(\theta)
=
\frac{1}{N}
\sum_{k=1}^{N}
\ell\!\left(L(q)\varepsilon_k(\theta)\right).
$$

For the three-dimensional position output,

$$
\ell(\varepsilon)
=
\frac12\varepsilon^\mathsf{T}\Lambda^{-1}\varepsilon.
$$

## Least-squares branch

If

$$
\widehat y_k=\Theta^\mathsf{T}\phi_k,
$$

then

$$
Y=\Phi\Theta+E
$$

and

$$
\widehat\Theta_{\mathrm{LS}}
=
(\Phi^\mathsf{T}\Phi)^{-1}\Phi^\mathsf{T}Y.
$$

This branch is the first implementation for the HYMN static experiment. More
general PEM structures can then be compared using the same validation split and
loss function.

## Interpretation for HYMN

- **Data:** GNSS/GPS, BLE, WiFi, and UWB features plus surveyed position.
- **Model structure:** a parameterized mapping from features to predicted
  position.
- **Prediction error:** the difference between surveyed and estimated position.
- **PEM:** parameter fitting by minimizing a defined error criterion.
- **Validation:** comparison on reference points not used for fitting.

The map deliberately puts validation after parameter estimation. A low training
criterion alone does not establish that a model generalizes to a new location.

## References

- Ljung, L. (1999). *System Identification: Theory for the User*, 2nd edition,
  Chapter 7.
- [HYMN official repository](https://github.com/TUD-ITVS/HYMN-dataset)
- [HYMN project page](https://paulschwarzbach.github.io/hymn/)
- [HYMN data descriptor](https://doi.org/10.1109/IEEEDATA.2026.3691044)
