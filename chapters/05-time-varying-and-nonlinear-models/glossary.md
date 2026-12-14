# Chapter 5 Glossary

This glossary follows Chapter 5 of Lennart Ljung's *System Identification:
Theory for the User*, 2nd edition, 1999, and extends the notation to the UWB
tag-anchor case study.

## 1. Time-varying and linearization concepts

| Term | Meaning | Notation or equation | Chapter reference |
|---|---|---|---|
| Linear time-varying system | A system that is linear in its input but whose dynamics can change with time. | $y(t)=\sum_{k=1}^{\infty}g(t,k)u(t-k)$. | (5.1)–(5.10) |
| Weighting function | Time-varying analogue of a discrete-time impulse response. | $g(t,k)$, with $k$ the lag and $t$ the observation time. | (5.1) |
| Time-varying state-space model | State and output equations whose matrices or functions depend on time. | $x(t+1)=A(t)x(t)+B(t)u(t)$. | (5.7)–(5.10) |
| Nominal trajectory | A reference state and input trajectory about which a nonlinear system is expanded. | $(x_0(t),u_0(t))$. | (5.8)–(5.10) |
| Linearization | First-order local approximation of a nonlinear model. | $\delta x^+=A_t\delta x+B_t\delta u$. | (5.8)–(5.10) |
| Jacobian | Matrix of first derivatives used in a local linearization. | $A_t=\partial f/\partial x$ and $B_t=\partial f/\partial u$. | (5.8)–(5.10) |
| Local model | Approximation valid near a selected trajectory or operating point. | $y\approx y_0+C_t\delta x+D_t\delta u$. | (5.8)–(5.10) |

## 2. Nonlinear model concepts

| Term | Meaning | Notation or equation | Chapter reference |
|---|---|---|---|
| Nonlinear regression | A model in which the output is a nonlinear function of regressors and parameters. | $y(t)=g(\varphi(t),\theta)+e(t)$. | (5.11)–(5.21) |
| Linear-in-parameters regression | A nonlinear signal relation whose unknown coefficients enter linearly. | $y(t)=\varphi^{\mathsf T}(t)\theta+e(t)$. | (5.11)–(5.15) |
| Static nonlinearity | Memoryless mapping applied to a signal at one time instant. | $v(t)=f(u(t),\theta_f)$. | (5.16)–(5.21) |
| Hammerstein model | Static input nonlinearity followed by linear dynamic behavior. | $v(t)=f(u(t))$, $y(t)=G(q)v(t)+e(t)$. | (5.16)–(5.21) |
| Nonlinear state-space model | State transition and output maps are nonlinear functions. | $x(t+1)=f(x(t),u(t),w(t),\theta)$. | (5.22)–(5.27) |
| Simulation model | A model that generates outputs from inputs and disturbances without measured-output feedback. | $x^+=f(x,u,w,\theta)$ and $y=h(x,u,v,\theta)$. | (5.22)–(5.27) |
| Predictor model | A model used to compute a conditional prediction from the data available before the prediction time. | $\widehat y(t\mid t-1,\theta)=\mathbb E_\theta[y(t)\mid Z_{t-1}]$. | (5.28)–(5.43) |
| Prediction error | Difference between the measured output and its conditional prediction. | $\varepsilon(t,\theta)=y(t)-\widehat y(t\mid t-1,\theta)$. | (5.28)–(5.43) |
| Conditional probability density | Distribution of the next observation conditioned on past information. | $p_\theta(y(t)\mid Z_{t-1})$. | (5.28)–(5.43) |
| Innovation | A prediction error with zero conditional mean at the true model. | $\mathbb E[\varepsilon(t)\mid Z_{t-1}]=0$. | (5.28)–(5.43) |
| Martingale difference | A random sequence whose conditional mean given the past is zero. | $\mathbb E[e(t)\mid Z_{t-1}]=0$. | (5.40)–(5.43) |

## 3. UWB channel and ranging concepts

| Term | Meaning | Notation or equation | Chapter reference |
|---|---|---|---|
| UWB | Radio waveform with very short pulses or large occupied bandwidth, giving fine delay resolution. | $s_k(t)=\sum_n c_np_{\mathrm{UWB}}(t-nT_c)$. | Case study |
| Preamble | Known training part of a packet used for synchronization and channel estimation. | $c_n$ in the known input waveform. | Case study |
| HRP-inspired waveform | Learning waveform using a 499.2 MHz chip grid; it is not a bit-exact hardware packet. | $T_c=1/(499.2\,\mathrm{MHz})$. | Case study |
| Channel impulse response | Complex path amplitudes indexed by delay. | $h_k[d]$ or $h_k(t,\tau)$. | (5.1), case study |
| Tapped-delay line | Finite set of discrete delay bins representing resolvable paths. | $h[d]=\sum_{\ell}h_\ell\delta[d-d_\ell]$. | Case study |
| Multipath component | One propagation path with its own delay, gain, and phase. | $\alpha_{\ell,k}e^{\mathrm{i}\phi_{\ell,k}}$ at $\tau_{\ell,k}$. | Case study |
| LOS | Line of sight; a direct geometric path exists. | $h_k[d_0]\ne0$ at the direct-path delay. | Case study |
| NLOS | Non-line of sight; the direct path is blocked or absent. | $h_k[d]=0$ before the first reflected path. | Case study |
| First path | Earliest path whose estimated magnitude exceeds the detection threshold. | $\widehat d_{\mathrm{first}}=\min\{d:\lvert\widehat h[d]\rvert>\gamma\}$. | Case study |
| TOA | Time of arrival of a detected path. | $\widehat\tau_{\mathrm{TOA}}=\widehat d_{\mathrm{first}}\Delta_\tau$. | Case study |
| TOF | Propagation time between tag and anchor. | $d=c\tau_{\mathrm{TOF}}$. | Case study |
| Doppler frequency | Frequency shift caused by relative motion along a path. | $\nu_{\ell,k}\approx-\mathbf v^{\mathsf T}\mathbf e_{\ell,k}/\lambda_c$. | Case study |
| Clock offset | Difference between tag and anchor time origins. | $b_k$ in $\tau_{0,k}=d_k/c+b_k$. | Case study |
| Clock drift | Time variation of relative clock offset. | $\dot b_k$. | Case study |
| Channel estimation matrix | Known convolution or correlation operator generated by the preamble. | $\mathbf z_k=\mathbf S_k\mathbf h_k+\mathbf v_k$. | Case study |
| Regularized least squares | Channel estimator that limits noise amplification in an ill-conditioned inverse problem. | $\widehat{\mathbf h}=(\mathbf S^{\mathsf H}\mathbf S+\lambda I)^{-1}\mathbf S^{\mathsf H}\mathbf z$. | Case study |
| Single-sided TWR | Range exchange using one round-trip measurement and one reply delay. | $\widehat\tau=(R_T-D_A)/2$. | Case study |
| Double-sided TWR | Range exchange using two round trips and two reply delays to reduce clock sensitivity. | $\widehat\tau=(R_1R_2-D_1D_2)/(R_1+R_2+D_1+D_2)$. | Case study |

## 4. Notation summary

| Symbol | Meaning | Typical unit | Usage |
|---|---|---|---|
| $t$ | Fast-time sample or continuous-time index. | sample or second | Waveform and channel equations |
| $k$ | Packet or slow-time index. | dimensionless | Motion and time-varying channel |
| $q$ | Forward shift operator. | dimensionless | Linear dynamic models |
| $u(t)$ | Input to a model. | signal unit | General system identification |
| $s_k(t)$ | Known transmitted UWB waveform. | normalized amplitude | Tag-anchor experiment |
| $r_k(t)$ | Received anchor waveform. | normalized amplitude | Channel output |
| $h_k(t,\tau)$ | Time-varying channel weighting function. | inverse second or normalized tap | LTV propagation model |
| $\mathbf h_k$ | Vector of channel taps. | complex amplitude | Channel estimation |
| $\theta$ | Unknown parameter vector. | mixed | Model structure |
| $Z_{t-1}$ | Information available before time $t$. | data set | Conditional prediction |
