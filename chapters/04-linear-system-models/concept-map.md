# Chapter 4 Concept Map

The diagram follows the progression of Chapter 4 from a general model set to
predictors, state-space representations, and identifiability.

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
    A["Model sets and model structures<br/>(4.1, 4.5)"]
    B["Transfer-function families<br/>(4.7)-(4.45)"]
    C["State-space and sampling<br/>(4.59)-(4.79)"]
    D["Kalman and innovations forms<br/>(4.81)-(4.96)"]
    E["Identifiability<br/>(4.106)-(4.145)"]
    F["MIMO and matrix fractions<br/>(4.49)-(4.58), 4A"]

    A --> B
    B --> C
    C --> D
    B --> E
    C --> E
    E --> F
~~~

## How to read the map

1. A model set contains candidate descriptions.
2. A model structure parameterizes that set by $\theta$.
3. Transfer-function and state-space forms provide different parameterizations.
4. The predictor filters determine the operational model.
5. Identifiability asks whether different parameter values produce the same
   predictor or system description.
6. The multivariable appendix extends these questions to matrix polynomials and
   canonical state-space forms.
