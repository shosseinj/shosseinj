# Seyyed Hossein Jafari

**AI researcher and electrical engineer** · PhD student at the University of Seville  
[University email](mailto:seyjaf@alum.us.es) · [LinkedIn](https://www.linkedin.com/in/jafari-hossein/) · [Research code](https://github.com/shosseinj?tab=repositories)

I work on spiking neural networks, medical imaging and building energy systems. I’ve also worked on FPGA video processing. I’m now studying the trade-off between forecast accuracy and energy per prediction.

[Publications](#publications) · [Forecasting](#neuromorphic-forecasting) · [Energy and control](#energy-and-control) · [Imaging](#medical-imaging) · [Decision support](#decision-support) · [Engineering](#engineering)

## Publications

- **[Spiking ConvNeXt](https://doi.org/10.1016/j.mlwa.2026.101008)** · Spike coding for sparse inference. *Machine Learning with Applications*, 25, 101008 (2026). [Related experiments](https://github.com/shosseinj/SpikingConvNeXt)
- **[Swin-Tempo](https://ieeexplore.ieee.org/document/11845692)** · Pulmonary nodule detection using a Swin Transformer and sequential modelling across CT slices. *IEEE Access* (2026).

<details>
<summary>Three research manuscripts</summary>

- [Cross-Level Residual Frequency-Guided Multi-Scale Refinement with a ConvNeXt Encoder for Polyp Segmentation](https://github.com/shosseinj/RFG-MSCB)
- Spike Timing Poisoning: Adversarial Drift in Quantum-Encoded Spike Trains
- Design and Evaluation of Novel Adaptive Mechanisms for Spiking Neural Networks

</details>

## Neuromorphic forecasting

I used 24 hours of [appliance readings](https://doi.org/10.24432/C5VC8G) from one home to forecast the next hour. Across four weeks, the temporal convolutional network had the lowest MAE (163.8 Wh). During the 52 high-load hours, the previous reading was a better forecast than any of the six neural models (736.0 Wh MAE).

[![One-hour forecast MAE (Wh). Lines show the range across training seeds.](https://raw.githubusercontent.com/shosseinj/probabilistic-load-forecasting/main/spiking/comparison.svg)](https://github.com/shosseinj/probabilistic-load-forecasting/tree/main/spiking)

[Study design](https://github.com/shosseinj/probabilistic-load-forecasting/tree/main/spiking) · [Hourly forecasts](https://github.com/shosseinj/probabilistic-load-forecasting/blob/main/spiking/forecasts.csv) · [Scores by seed](https://github.com/shosseinj/probabilistic-load-forecasting/blob/main/spiking/scores.csv) · [Prediction intervals](https://github.com/shosseinj/probabilistic-load-forecasting)

<details>
<summary>Spiking vs. continuous activations at 305 parameters</summary>

Adding the previous reading as a shortcut reduced the spiking model’s MAE from 204.1 to 181.2 Wh. I then compared two versions of the same 305-parameter network with that shortcut.

| Activation | All hours | High-load hours |
| --- | ---: | ---: |
| Continuous | 178.1 Wh | 811.9 Wh |
| Spiking | 181.2 Wh | 794.8 Wh |

This exploratory comparison covers one household and three training seeds. I identified high-load hours retrospectively using the training set’s 90th percentile. Detecting peaks in advance is a separate task.

[Training code](https://github.com/shosseinj/probabilistic-load-forecasting/blob/main/spiking/benchmark.py) · [Reproduction steps](https://github.com/shosseinj/probabilistic-load-forecasting/tree/main/spiking#reproduce)

</details>

The benchmark reports CPU timing and spike activity. I plan to measure energy per forecast on the same GPU for each model, one prediction at a time. The [measurement script](https://github.com/shosseinj/probabilistic-load-forecasting/blob/main/spiking/energy.py) still needs hardware validation.

## Energy and control

| Experiment | What I found |
| --- | --- |
| [Building microgrid](https://github.com/shosseinj/building-microgrid-mpc) | Charging a battery and a chilled-water tank at the cheapest hour created a 12 kW peak. An 8 kW cap raised the simulated daily bill from €26.94 to €27.77. [60 scenarios](https://github.com/shosseinj/building-microgrid-mpc/blob/main/results/sensitivity.csv) |
| [Sensor fusion](https://github.com/shosseinj/building-sensor-fusion) | I injected a 3 °C fault into measured room temperatures. Screening cut the Kalman filter’s RMSE from 1.34 to 0.44 °C but nearly doubled it when the sensor was healthy. |
| [Predictive heating control](https://github.com/shosseinj/building-thermal-identification/tree/main/twin) | Rejecting a simulated 2.5 °C sensor bias kept the room closer to its target temperature but required more heating. [Controller trials](https://github.com/shosseinj/building-thermal-identification/blob/main/twin/runs.csv) |
| [Thermal storage](https://github.com/shosseinj/pcm-testbench) | Shifting the simulated freezing interval by 2 °C barely changed the energy balance, yet discharge temperature RMSE rose from 0.19 to 1.00 °C. [C11 sensor replay](https://github.com/shosseinj/pcm-testbench/blob/main/logger/replay.c) |

[Battery dispatch](https://github.com/shosseinj/risk-aware-battery-dispatch) · [Feeder coordination](https://github.com/shosseinj/distributed-energy-admm) · [Event-triggered sensing](https://github.com/shosseinj/event-triggered-hvac)

## Medical imaging

At Sharif Clinic, I worked on [registering paired lung CT scans](https://github.com/shosseinj/lung_clinic_sharif) to quantify air trapping by lobe. Aligning the scans lets us compare the same lung regions at different stages of breathing.

- **[Polyp segmentation](https://github.com/shosseinj/Convnext-unet)** · I trained on Kvasir-SEG and CVC-ClinicDB. External Dice scores ranged from 0.775 on CVC-ColonDB to 0.899 on CVC-300 in the linked evaluation. [Training protocol](https://github.com/shosseinj/Convnext-unet/blob/main/ABLATION_TRAINING_PROTOCOL.md) · [Dataset results](https://github.com/shosseinj/Convnext-unet/blob/main/all_dataset_eval_results.csv)
- **[Brain networks](https://github.com/shosseinj/morphometric-network-stability)** · A simulated scanner shift reversed a group difference. Adjusting for site recovered its direction each time I left one of four sites out. [Site-by-site results](https://github.com/shosseinj/morphometric-network-stability/blob/main/results/leave_site_out.csv)

## Decision support

**[Shortlists under changing review capacity](https://github.com/shosseinj/shosseinj/tree/main/research/fair-allocation)**

Across 250 simulated lists of 200 requests, group selection rates matched at 40 places but differed by **5.32 percentage points** on average among the first ten. I used [dynamic programming](https://github.com/shosseinj/shosseinj/blob/main/research/fair-allocation/allocation.py) to enforce the constraint at 10, 20 and 40 places together.

<details>
<summary>Reproduce the shortlist experiment with Python 3.12</summary>

```bash
git clone --depth 1 https://github.com/shosseinj/shosseinj.git
cd shosseinj/research/fair-allocation
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest -v
python allocation.py
python plot.py
```

[Summary](https://github.com/shosseinj/shosseinj/blob/main/research/fair-allocation/summary.csv) · [All trials](https://github.com/shosseinj/shosseinj/blob/main/research/fair-allocation/trials.csv) · [Solver tests](https://github.com/shosseinj/shosseinj/blob/main/research/fair-allocation/test_allocation.py)

</details>

**[Alert ranking at a fixed workload](https://github.com/shosseinj/ueba-alert-calibration)**

I held the workload fixed at 1,866 reviews and let a peer comparison replace the last alert of the day. Detections of an unseen pattern rose from 2 to 31 out of 480, while total detections fell from 518 to 475 in [simulated trials](https://github.com/shosseinj/ueba-alert-calibration/blob/main/results/matched.csv).

## Engineering

- [Spiking vision](https://github.com/shosseinj/SNN-only-Convnext) · In follow-up ConvNeXt experiments, I compare two ways to classify an image using spike timing. One uses the first spike and the other combines spikes over time.
- [Multi-camera inference](https://github.com/shosseinj/deepstream_mediamtx) · I batch frames from several cameras in NVIDIA DeepStream and deliver a separate WebRTC stream for each camera through MediaMTX.

I welcome collaborations on neuromorphic forecasting, embedded inference and industrial sensing. [Get in touch](mailto:seyjaf@alum.us.es)
