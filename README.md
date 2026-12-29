# Seyyed Hossein Jafari

**PhD student at the University of Seville** · Electrical engineer  
[Email](mailto:seyjaf@alum.us.es) · [LinkedIn](https://www.linkedin.com/in/jafari-hossein/) · [All repositories](https://github.com/shosseinj?tab=repositories)

I study spiking neural networks for vision and time series. I’m comparing small networks for electricity forecasting, with a particular interest in the energy cost of making one prediction on embedded hardware.

## Journal papers

**[Spiking ConvNeXt](https://doi.org/10.1016/j.mlwa.2026.101008)** · *Machine Learning with Applications* 25 (2026)  
I studied how to encode image features as spike times in a ConvNeXt classifier. [Training and evaluation](https://github.com/shosseinj/SpikingConvNeXt)

**[Swin-Tempo](https://ieeexplore.ieee.org/document/11845692)** · *IEEE Access* (2026)  
We combined a Swin Transformer with a sequence model to detect pulmonary nodules across neighbouring CT slices.

## Computer vision

<p>
<a href="https://github.com/shosseinj/ConvNeXt/blob/main/Evaluation/layer_sparsity_figure/layer_sparsity_cifar10_cifar100.png"><img width="48%" src="https://raw.githubusercontent.com/shosseinj/ConvNeXt/main/Evaluation/layer_sparsity_figure/layer_sparsity_cifar10_cifar100.png" alt="Layer sparsity on CIFAR-10 and CIFAR-100. PW2 outputs become much sparser in stage two."></a>
<a href="https://github.com/shosseinj/RFG-MSCB/blob/main/media/hosein.png"><img width="48%" src="https://raw.githubusercontent.com/shosseinj/RFG-MSCB/main/media/hosein.png" alt="ConvNeXt encoder and segmentation decoder with frequency-guided refinement at stage three."></a>
</p>

**[Layer sparsity](https://github.com/shosseinj/ConvNeXt/blob/main/Evaluation/layer_sparsity_figure/LAYER_SPARSITY_ANALYSIS.md)** · On CIFAR-10, sparsity in the second pointwise layer jumped from 23% to 98% at the start of stage 2. The plot shows the mean and standard deviation across three seeds.

**[Polyp segmentation](https://github.com/shosseinj/RFG-MSCB/blob/main/sections/03_method.tex)** · We use low- and high-frequency features to adjust the contributions of three decoder branches (1 × 1, 3 × 3 and 5 × 5). [Manuscript](https://github.com/shosseinj/RFG-MSCB/blob/main/manuscript.pdf) · [Related U-Net experiments](https://github.com/shosseinj/Convnext-unet)

## Electricity forecasting

I compared [six neural models and two baselines](https://github.com/shosseinj/probabilistic-load-forecasting/tree/main/spiking) on 672 hours of appliance readings from one household. A temporal convolutional network had the lowest overall error. During the 52 high-load hours, repeating the previous reading beat every trained model.

To isolate the effect of spiking, I compared two **305-parameter** networks using the same inputs and training protocol.

| One-hour forecast | MAE (Wh) | High-load MAE (Wh) |
| --- | ---: | ---: |
| Continuous | **178.1** | 811.9 |
| Spiking | 181.2 | **794.8** |

These errors are averages over three training seeds. I’ve recorded CPU time and spike activity. My next experiment will measure energy per prediction on the same device for both models.

[Hourly predictions](https://github.com/shosseinj/probabilistic-load-forecasting/blob/main/spiking/forecasts.csv) · [Scores by seed](https://github.com/shosseinj/probabilistic-load-forecasting/blob/main/spiking/scores.csv) · [Measurement code](https://github.com/shosseinj/probabilistic-load-forecasting/blob/main/spiking/energy.py)

## Building energy systems

- **[Microgrid dispatch](https://github.com/shosseinj/building-microgrid-mpc)** · Charging a battery and a chilled-water tank at the cheapest hour created a 12 kW peak. An 8 kW cap raised the simulated daily bill from €26.94 to €27.77.
- **[Temperature sensing](https://github.com/shosseinj/building-sensor-fusion)** · Rejecting inconsistent readings helped when I injected a 3 °C fault into a real temperature trace. With no fault, the same rule nearly doubled the error.
- **[Thermal storage](https://github.com/shosseinj/pcm-testbench)** · A simulated shift in freezing temperature barely changed the energy balance, even as the temperature error grew fivefold. [C11 sensor replay](https://github.com/shosseinj/pcm-testbench/blob/main/logger/replay.c)

<details>
<summary>Further work in imaging, control and decision support</summary>

My early hardware work involved FPGA video processing with custom VGA and USB interfaces. At Sharif Clinic I worked on [registering paired lung CT scans](https://github.com/shosseinj/lung_clinic_sharif) to quantify air trapping by lobe. My [multi-camera pipeline](https://github.com/shosseinj/deepstream_mediamtx) batches inference with NVIDIA DeepStream and delivers a separate WebRTC stream for each camera.

- [Predictive heating control](https://github.com/shosseinj/building-thermal-identification/tree/main/twin) · Simulated heating with a biased sensor and an independent forecasting test on measured temperatures.
- [Battery dispatch](https://github.com/shosseinj/risk-aware-battery-dispatch) · [Feeder coordination](https://github.com/shosseinj/distributed-energy-admm) · [Event-triggered sensing](https://github.com/shosseinj/event-triggered-hvac)
- [Brain networks](https://github.com/shosseinj/morphometric-network-stability) · How scanner differences can reverse a group comparison in a four-site simulation.
- [Fair allocation](https://github.com/shosseinj/shosseinj/tree/main/research/fair-allocation) · How group selection rates change when a reviewer can read only the first ten of 40 shortlisted requests.
- [Alert ranking](https://github.com/shosseinj/ueba-alert-calibration) · How often an unseen pattern reaches an analyst under a fixed daily review budget.
- [Spiking vision](https://github.com/shosseinj/SNN-only-Convnext) · Comparing first-spike and time-weighted readouts.

</details>

<details>
<summary>Research manuscripts</summary>

- [Cross-Level Residual Frequency-Guided Multi-Scale Refinement with a ConvNeXt Encoder for Polyp Segmentation](https://github.com/shosseinj/RFG-MSCB)
- Spike Timing Poisoning: Adversarial Drift in Quantum-Encoded Spike Trains
- Design and Evaluation of Novel Adaptive Mechanisms for Spiking Neural Networks

</details>

I’d be glad to hear from researchers working on embedded inference or industrial sensing. [seyjaf@alum.us.es](mailto:seyjaf@alum.us.es)
