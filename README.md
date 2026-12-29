# Hossein Jafari

I’m an AI researcher and engineer working on spiking neural networks, energy systems and medical imaging. I’m exploring whether a spiking network can match a conventional model’s forecasting accuracy while using less energy per prediction on the same hardware.

## Spiking neural networks

My [Spiking ConvNeXt](https://github.com/shosseinj/SpikingConvNeXt) experiments start from pretrained weights and use timing and sparsity penalties during training. In a separate [time-to-first-spike implementation](https://github.com/shosseinj/SNN-only-Convnext), each neuron fires at most once.

The [evaluation code](https://github.com/shosseinj/SNN-only-Convnext/blob/main/evaluator.py) counts spikes and estimates synaptic operations. Measuring energy per inference on hardware is the next step.

## Forecasting and building control

**[How reliable are load forecasts during peak hours?](https://github.com/shosseinj/probabilistic-load-forecasting)**

I tested one-hour-ahead forecasts on four weeks of appliance readings from one home in Belgium. The rolling prediction intervals covered **94.3%** of all 672 observations, but only **68.9%** of the 61 high-load hours.

[![Six days of appliance energy readings. Orange dots mark hours when usage exceeded the forecast interval.](assets/load-forecast.svg)](https://github.com/shosseinj/probabilistic-load-forecasting/blob/main/results/intervals.csv)

<sub>Six days of hourly readings from [Luis Candanedo’s UCI dataset](https://doi.org/10.24432/C5VC8G) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [Forecasts](https://github.com/shosseinj/probabilistic-load-forecasting/blob/main/results/intervals.csv) · [Backtest code](https://github.com/shosseinj/probabilistic-load-forecasting/blob/main/study.py)</sub>

| Project | Experiment |
| :--- | :--- |
| [Event-triggered HVAC](https://github.com/shosseinj/event-triggered-hvac) | With 10% simulated packet loss, a prediction-based trigger [attempted transmission](https://github.com/shosseinj/event-triggered-hvac/blob/main/results/summary.csv) once every eight samples on average. |
| [Sensor fusion](https://github.com/shosseinj/building-sensor-fusion) | Injected faults into measured room temperatures to test when a Kalman filter should reject a reading. |
| [Microgrid control](https://github.com/shosseinj/building-microgrid-mpc) | Simulated how an 8 kW grid limit changes battery and chilled-water storage schedules under predictive control. |
| [Thermal storage test bench](https://github.com/shosseinj/pcm-testbench) | Replayed simulated sensor currents in C, then checked temperature errors and energy balance in Python. |

## Medical imaging and video

- **[Swin-Tempo](https://ieeexplore.ieee.org/document/11845692)** — Our paper on detecting lung nodules by treating successive CT slices as a video sequence.
- **[ConvNeXt U-Net](https://github.com/shosseinj/Convnext-unet)** — Polyp segmentation experiments with multi-dataset evaluation and frame-by-frame video inference.
- **[Multi-camera video analytics](https://github.com/shosseinj/deepstream_mediamtx)** — I use NVIDIA DeepStream to batch inference across cameras and MediaMTX to deliver separate WebRTC streams.

I welcome collaborations on neuromorphic forecasting, embedded inference and industrial sensing.
