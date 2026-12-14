# Chapter 5 Concept Map

The map connects the UWB experiment to the main model classes in Chapter 5.
Start at the known tag waveform and follow the path to channel estimation and
ranging. The lower branch shows how the fixed experiment is extended to
time-varying and nonlinear models.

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
    A["Known UWB waveform"]
    B["Fixed multipath"]
    C["LOS or NLOS taps"]
    D["Anchor correlator"]
    E["First-path TOA"]
    F["Two-way range"]
    G["Time-varying channel"]
    H["Linearization"]
    I["Nonlinear regression"]
    J["Nonlinear state-space"]
    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    D --> G
    G --> H
    G --> I
    G --> J
~~~

## How to read the map

- The first branch is linear system identification: a known input passes
  through a fixed channel and produces a measurable output.
- The correlator converts the received waveform into a channel-response
  sequence.
- The first-path detector turns that response into a time-of-arrival feature.
- Two-way timestamp processing turns the feature into a range estimate.
- Motion, clock drift, Doppler, delay interpolation, and receiver nonlinearities
  motivate the lower Chapter 5 model classes.
