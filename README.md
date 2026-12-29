# Seyyed Hossein Jafari

**Electrical engineer and PhD student at the University of Seville**  
[Email](mailto:seyjaf@alum.us.es) · [LinkedIn](https://www.linkedin.com/in/jafari-hossein/) · [Repositories](https://github.com/shosseinj?tab=repositories)

I study spiking neural networks for computer vision and time series. My current work compares electricity forecasts from spiking and conventional networks of the same size.

[Publications](#publications) · [Forecasting](#electricity-forecasting) · [Imaging](#computer-vision-and-medical-imaging) · [Control](#control-and-instrumentation) · [Video systems](#multi-camera-video) · [Decision support](#decision-support)

[![Hourly appliance consumption over four weeks and the forecast on 26 May. The network follows the largest peak one hour late.](assets/featured/household.png)](https://github.com/shosseinj/probabilistic-load-forecasting/tree/main/spiking)

The largest peak in four weeks of [household readings](https://doi.org/10.24432/C5VC8G) arrived at 16:00 on 26 May. My spiking model predicted **0.35 kWh** for that hour and the meter recorded **2.97 kWh**. The forecast caught up an hour later. [Hourly predictions](https://github.com/shosseinj/probabilistic-load-forecasting/blob/main/spiking/forecasts.csv)

## Publications

**[Spiking ConvNeXt](https://doi.org/10.1016/j.mlwa.2026.101008)** · *Machine Learning with Applications* 25 (2026)  
I studied how to encode image features as spike times in a ConvNeXt classifier. [Training and evaluation](https://github.com/shosseinj/SpikingConvNeXt)

**[Swin-Tempo](https://ieeexplore.ieee.org/document/11845692)** · *IEEE Access* (2026)  
We combined a Swin Transformer with a sequence model to detect pulmonary nodules across neighbouring CT slices.

<details>
<summary>Three research manuscripts</summary>

- [Cross-Level Residual Frequency-Guided Multi-Scale Refinement with a ConvNeXt Encoder for Polyp Segmentation](https://github.com/shosseinj/RFG-MSCB)
- Spike Timing Poisoning: Adversarial Drift in Quantum-Encoded Spike Trains
- Design and Evaluation of Novel Adaptive Mechanisms for Spiking Neural Networks

</details>

## Electricity forecasting

I compared six neural networks and two baselines on 672 hours of appliance readings from one home. A temporal convolutional network had the lowest overall error. During the 52 high-load hours, repeating the previous reading beat every trained model.

To isolate the effect of spiking, I trained two **305-parameter** networks with the same protocol. The table shows averages over three seeds.

| One-hour forecast | MAE (Wh) | High-load MAE (Wh) |
| --- | ---: | ---: |
| Continuous | **178.1** | 811.9 |
| Spiking | 181.2 | **794.8** |

I’ve measured CPU time and spike activity. I plan to measure energy per prediction on the same device for both models.

[PyTorch benchmark](https://github.com/shosseinj/probabilistic-load-forecasting/tree/main/spiking) · [Scores by seed](https://github.com/shosseinj/probabilistic-load-forecasting/blob/main/spiking/scores.csv) · [Measurement code](https://github.com/shosseinj/probabilistic-load-forecasting/blob/main/spiking/energy.py)

## Computer vision and medical imaging

| Project figure | Research and implementation |
| --- | --- |
| [![Layer sparsity on CIFAR-10 and CIFAR-100](assets/featured/sparsity.png)](https://github.com/shosseinj/ConvNeXt/blob/main/Evaluation/layer_sparsity_figure/layer_sparsity_cifar10_cifar100.png) | **[Spiking ConvNeXt](https://github.com/shosseinj/ConvNeXt/blob/main/Evaluation/layer_sparsity_figure/LAYER_SPARSITY_ANALYSIS.md)**<br><br>At the start of stage 2, sparsity in the second pointwise layer rose from 23% to 98% on CIFAR-10. I tracked both pointwise layers through 12 blocks across three seeds.<br><br>[Layer statistics](https://github.com/shosseinj/ConvNeXt/blob/main/Evaluation/layer_sparsity_figure/layer_sparsity_mean_std.csv) · [First-spike readouts](https://github.com/shosseinj/SNN-only-Convnext) |
| [![Polyp segmentation network with frequency-guided refinement](assets/featured/decoder.png)](https://github.com/shosseinj/RFG-MSCB/blob/main/media/hosein.png) | **[Polyp segmentation](https://github.com/shosseinj/RFG-MSCB/blob/main/manuscript.pdf)**<br><br>We used low- and high-frequency features to adjust the contributions of three decoder branches. The diagram shows where the frequency information enters the network.<br><br>[Method](https://github.com/shosseinj/RFG-MSCB/blob/main/sections/03_method.tex) · [Related U-Net experiments](https://github.com/shosseinj/Convnext-unet) |
| [![CT viewer displaying a synthetic phantom with illustrative masks](assets/featured/viewer.png)](https://github.com/shosseinj/total-segmentator/blob/main/docs/images/viewer.png) | **[Portable CT viewer](https://github.com/shosseinj/total-segmentator)**<br><br>The GPU service packages a DICOM study, masks and measurements into an offline HTML viewer. The screenshot uses a synthetic phantom and illustrative masks.<br><br>[Viewer verification](https://github.com/shosseinj/total-segmentator/blob/main/docs/viewer-package-verification.md) |

At Sharif Clinic, I worked on [registering paired lung CT scans](https://github.com/shosseinj/lung_clinic_sharif) to quantify air trapping by lobe. In a separate [brain network simulation](https://github.com/shosseinj/morphometric-network-stability), I tested how differences between scanners can reverse a group comparison.

## Control and instrumentation

[![Simulated room temperature with and without screening during a 12-hour sensor fault.](assets/featured/heating.png)](https://github.com/shosseinj/building-thermal-identification/tree/main/twin)

I simulated a room sensor reading 2.5 °C too warm for 12 hours. The controller reduced heating and the room fell below 20 °C. Screening the measurements kept it near the 21 °C lower limit but used more heat. [Controller](https://github.com/shosseinj/building-thermal-identification/blob/main/twin/experiment.py) · [Five-seed results](https://github.com/shosseinj/building-thermal-identification/blob/main/twin/runs.csv)

- **[Microgrid dispatch](https://github.com/shosseinj/building-microgrid-mpc)** · Charging a battery and a chilled-water tank at the cheapest hour created a 12 kW peak. An 8 kW cap raised the simulated daily bill from €26.94 to €27.77.
- **[Thermal storage](https://github.com/shosseinj/pcm-testbench)** · Shifting the simulated freezing interval barely changed the energy balance, yet the temperature error grew fivefold. [C11 sensor replay](https://github.com/shosseinj/pcm-testbench/blob/main/logger/replay.c)
- **[Sensor fusion](https://github.com/shosseinj/building-sensor-fusion)** · A filter that helped with a 3 °C fault nearly doubled the error when the sensor was healthy.

[Battery dispatch](https://github.com/shosseinj/risk-aware-battery-dispatch) · [Feeder coordination](https://github.com/shosseinj/distributed-energy-admm) · [Event-triggered sensing](https://github.com/shosseinj/event-triggered-hvac)

## Multi-camera video

[![Three camera feeds share a DeepStream GPU batch and return to individual WebRTC streams.](assets/featured/streams.png)](https://github.com/shosseinj/deepstream_mediamtx)

My earlier video work used FPGA hardware with custom VGA and USB interfaces. In this [DeepStream pipeline](https://github.com/shosseinj/deepstream_mediamtx), I batch frames from several cameras for GPU inference, preserve each camera’s identity and deliver separate WebRTC streams through MediaMTX.

[FastAPI service](https://github.com/shosseinj/deepstream_mediamtx/blob/main/app/main.py) · [GStreamer pipeline](https://github.com/shosseinj/deepstream_mediamtx/blob/main/app/deepstream/task_pipeline.py) · [Routing tests](https://github.com/shosseinj/deepstream_mediamtx/blob/main/tests/test_deepstream_routing.py)

## Decision support

**[Fair allocation](https://github.com/shosseinj/shosseinj/tree/main/research/fair-allocation)** · A reviewer can usually read 40 requests but has time for only ten today. Across 250 simulations, lists balanced at 40 still had a 5.32 percentage point average gap in group selection rates at ten. I used [dynamic programming](https://github.com/shosseinj/shosseinj/blob/main/research/fair-allocation/allocation.py) to constrain the ranking at several cutoffs.

**[Alert ranking](https://github.com/shosseinj/ueba-alert-calibration)** · At a fixed workload of 1,866 reviews, a peer-based rule caught 31 examples of a previously unseen pattern, up from two. Overall detections fell from 518 to 475 in the same [simulated trials](https://github.com/shosseinj/ueba-alert-calibration/blob/main/results/matched.csv).

[Figure sources and reproduction instructions](assets/featured/README.md) · [seyjaf@alum.us.es](mailto:seyjaf@alum.us.es)
