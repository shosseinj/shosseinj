# Seyyed Hossein Jafari

**AI researcher and electrical engineer** · PhD student at the University of Seville  
[University email](mailto:seyjaf@alum.us.es) · [LinkedIn](https://www.linkedin.com/in/jafari-hossein/) · [Research code](https://github.com/shosseinj?tab=repositories)

I study spiking neural networks, medical imaging and energy systems. I’m particularly interested in what happens when a model has to work with limited computing power, noisy sensors or a fixed number of decisions per day.

## Journal papers

- **[Spiking ConvNeXt](https://doi.org/10.1016/j.mlwa.2026.101008)** · Spike coding for sparse inference. *Machine Learning with Applications*, 25, 101008 (2026). [Related experiments](https://github.com/shosseinj/SpikingConvNeXt)
- **[Swin-Tempo](https://ieeexplore.ieee.org/document/11845692)** · Pulmonary nodule detection using a Swin Transformer and sequential modelling across CT slices. *IEEE Access* (2026).

<details>
<summary>Three research manuscripts</summary>

- [Cross-Level Residual Frequency-Guided Multi-Scale Refinement with a ConvNeXt Encoder for Polyp Segmentation](https://github.com/shosseinj/RFG-MSCB)
- Spike Timing Poisoning: Adversarial Drift in Quantum-Encoded Spike Trains
- Design and Evaluation of Novel Adaptive Mechanisms for Spiking Neural Networks

</details>

## Can a small spiking network forecast electricity demand?

I compared six neural models and two simple baselines on **672 hours** of appliance readings from one household. Adding a shortcut from the previous reading reduced the spiking model’s mean absolute error from **204.1 to 181.2 Wh**. Temporal convolution led overall at **163.8 Wh**. During the 52 high-load hours, repeating the previous reading worked best.

[![Forecast error across all hours and high-load hours. Lower is better.](https://raw.githubusercontent.com/shosseinj/probabilistic-load-forecasting/main/spiking/comparison.svg)](https://github.com/shosseinj/probabilistic-load-forecasting/tree/main/spiking)

[Experiment and limitations](https://github.com/shosseinj/probabilistic-load-forecasting/tree/main/spiking) · [Results by seed](https://github.com/shosseinj/probabilistic-load-forecasting/blob/main/spiking/scores.csv) · [Prediction intervals](https://github.com/shosseinj/probabilistic-load-forecasting)

The next question is how much energy each prediction costs on the same hardware. The current benchmark reports CPU timing and spike activity. Board energy remains unmeasured.

## Selected experiments

| Study | What I tested |
| --- | --- |
| [Spiking vision](https://github.com/shosseinj/SNN-only-Convnext) | How first-spike timing and the choice of readout affect a ConvNeXt classifier. |
| [Microgrid control](https://github.com/shosseinj/building-microgrid-mpc) | How an 8 kW grid limit changes battery and chilled-water storage schedules in simulation. |
| [Thermal storage](https://github.com/shosseinj/pcm-testbench) | Why an energy balance can miss a simulated phase-change error. Includes a C11 sensor replay. |
| [Thermal control](https://github.com/shosseinj/building-thermal-identification/tree/main/twin) | How a biased sensor affects predictive control, with a separate forecast test on measured room temperatures. |
| [Brain networks](https://github.com/shosseinj/morphometric-network-stability) | Whether a simulated scanner shift can reverse a group difference across four sites. |
| [Behavioural alerts](https://github.com/shosseinj/ueba-alert-calibration) | How alternative review policies perform under an identical daily workload on synthetic data. |
| [Fair allocation](https://github.com/shosseinj/shosseinj/tree/main/research/fair-allocation) | Whether a list balanced at 20% capacity stays balanced when only the first 5% of cases receive review. |

## Engineering

At Sharif Clinic, I worked on [registering paired lung CT scans](https://github.com/shosseinj/lung_clinic_sharif) to quantify air trapping by lobe. My [multi-camera video pipeline](https://github.com/shosseinj/deepstream_mediamtx) batches inference with NVIDIA DeepStream and delivers separate WebRTC streams.

I welcome collaborations on neuromorphic forecasting, embedded inference and industrial sensing.
