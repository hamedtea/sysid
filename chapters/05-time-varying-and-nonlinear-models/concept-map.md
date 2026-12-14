# Chapter 5 Concept Map

This map summarizes the theoretical development of Chapter 5 in Lennart
Ljung's *System Identification: Theory for the User*, 2nd edition, 1999. It
does not describe a particular application or simulation. The chapter moves
from linear time-varying descriptions to nonlinear regressions and
state-space models, and then distinguishes predictors from simulation models.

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
    A["Time-varying weighting function"]
    B["Time-varying state space"]
    C["Local linearization"]
    D["Nonlinear regression"]
    E["Hammerstein model"]
    F["Nonlinear state space"]
    G["Predictor model"]
    H["Conditional density"]
    I["Simulation model"]
    J["Innovation property"]
    A --> B
    B --> C
    C --> D
    D --> E
    D --> F
    D --> G
    F --> I
    G --> H
    H --> J
    G --> I
~~~

## How to read the map

1. Section 5.1 generalizes the impulse-response idea to a
   time-dependent weighting function.
2. A time-varying state-space representation gives another description of the
   same linear dynamics.
3. Linearization connects a nonlinear system to a local time-varying linear
   model around a nominal trajectory.
4. Section 5.2 describes nonlinear models through regressors and parameters.
   Hammerstein models are a structured case with a static nonlinearity followed
   by linear dynamics.
5. Section 5.3 uses nonlinear state equations and output equations to define a
   simulation model.
6. Section 5.4 introduces the predictor model, conditional distributions, and
   the innovation or martingale-difference property.

## Equation anchors

### 1. Linear time-varying description

The time-varying analogue of a causal linear convolution is represented by a
weighting function:

~~~math
y(t)=\sum_{k=1}^{\infty}g(t,k)u(t-k)+e(t).
~~~

The lag $k$ describes the input delay, while $t$ allows the system dynamics to
change with time. This branch corresponds to equations (5.1)–(5.10).

### 2. Local linearization

For a nonlinear state transition

~~~math
x(t+1)=f\bigl(x(t),u(t),\theta\bigr),
~~~

small deviations around a nominal trajectory produce a local model of the
form

~~~math
\delta x(t+1)
=
A(t)\delta x(t)+B(t)\delta u(t),
~~~

where $A(t)$ and $B(t)$ are Jacobian matrices evaluated along the nominal
trajectory. This explains the connection from time-varying linear models to
nonlinear models.

### 3. Nonlinear regression and Hammerstein structure

A nonlinear regression uses measured or constructed regressors:

~~~math
y(t)=g\bigl(\varphi(t),\theta\bigr)+e(t).
~~~

A Hammerstein model is a structured nonlinear regression in which a static
nonlinearity is followed by linear dynamics:

~~~math
v(t)=f\bigl(u(t)\bigr),
\qquad
y(t)=G(q)v(t)+e(t).
~~~

These constructions belong to equations (5.11)–(5.21).

### 4. Nonlinear state-space simulation

The state-space branch uses

~~~math
x(t+1)=f\bigl(x(t),u(t),w(t),\theta\bigr),
\qquad
y(t)=h\bigl(x(t),u(t),v(t),\theta\bigr).
~~~

This model generates a state and output trajectory from inputs and
disturbances. It corresponds to equations (5.22)–(5.27).

### 5. Predictor and innovation

The predictor branch uses information available before time $t$:

~~~math
\widehat y(t\mid t-1,\theta)
=
\mathbb E_\theta\!\left[y(t)\mid Z_{t-1}\right],
\qquad
\varepsilon(t,\theta)
=
y(t)-\widehat y(t\mid t-1,\theta).
~~~

At the true model, the innovation has zero conditional mean:

~~~math
\mathbb E\!\left[\varepsilon(t,\theta_0)\mid Z_{t-1}\right]=0.
~~~

This distinguishes prediction from simulation and leads to the
martingale-difference property discussed in equations (5.28)–(5.43).

## Section-to-concept correspondence

- **5.1:** time-varying weighting functions, state-space descriptions, and
  linearization;
- **5.2:** nonlinear models as regressions, including Hammerstein structures;
- **5.3:** nonlinear state-space and simulation models;
- **5.4:** formal predictor, conditional-density, simulation, and innovation
  concepts;
- **5.5:** summary of the model classes and their relationships.
