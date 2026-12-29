# Figures on the research profile

[Back to the profile](../../README.md)

## Reproducing the plots

Use Python 3 with Matplotlib, NumPy and pandas. Place local copies of [probabilistic-load-forecasting](https://github.com/shosseinj/probabilistic-load-forecasting) and [building-thermal-identification](https://github.com/shosseinj/building-thermal-identification) alongside the profile repository. From the root of the profile repository run

```bash
python assets/featured/draw.py ..
```

The script regenerates `household.png`, `heating.png` and `streams.png` in this directory. The first two use the saved predictions and traces. The third is a schematic.

### Hourly electricity demand

[Forecasts](https://github.com/shosseinj/probabilistic-load-forecasting/blob/main/spiking/forecasts.csv) · [Benchmark](https://github.com/shosseinj/probabilistic-load-forecasting/tree/main/spiking)

The heatmap covers 672 successive one-hour observations from 29 April to 27 May 2016. Light grey cells at the edges are outside the test period. The colour scale uses a power transform to make low loads easier to distinguish. The line plot selects the calendar day with the highest recorded hourly demand and displays one model run (`LIF-skip_13`). It is a retrospective example. The comparison table in the profile averages MAE over seeds 13, 37 and 71.

Data from Luis Candanedo, [Appliances Energy Prediction](https://doi.org/10.24432/C5VC8G), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The benchmark aggregates the original ten-minute readings into hourly totals. The figure converts Wh to kWh.

### Simulated heating

[Controller and assumptions](https://github.com/shosseinj/building-thermal-identification/tree/main/twin) · [Ordinary filter](https://github.com/shosseinj/building-thermal-identification/blob/main/twin/ordinary.csv) · [Gated filter](https://github.com/shosseinj/building-thermal-identification/blob/main/twin/gated.csv)

The plot uses the simulated room temperature in each controller run. Shading covers the 24 half-hour samples with a +2.5 °C sensor bias. This is the first trial. The [run table](https://github.com/shosseinj/building-thermal-identification/blob/main/twin/runs.csv) contains all five seeds.

### Multi-camera inference

The diagram follows the [DeepStream task pipeline](https://github.com/shosseinj/deepstream_mediamtx/blob/main/app/deepstream/task_pipeline.py). Three cameras illustrate how source identity survives batching. Camera count and box positions are illustrative.

## Project images

The profile uses smaller PNG versions of the following original files.

- [Activation sparsity](https://github.com/shosseinj/ConvNeXt/blob/main/Evaluation/layer_sparsity_figure/layer_sparsity_cifar10_cifar100.png) across twelve ConvNeXt blocks on CIFAR-10 and CIFAR-100. [Measurements](https://github.com/shosseinj/ConvNeXt/blob/main/Evaluation/layer_sparsity_figure/layer_sparsity_mean_std.csv)
- [Segmentation architecture](https://github.com/shosseinj/RFG-MSCB/blob/main/media/hosein.png) from the [RFG-MSCB manuscript](https://github.com/shosseinj/RFG-MSCB/blob/main/manuscript.pdf).
- [Offline viewer](https://github.com/shosseinj/total-segmentator/blob/main/docs/images/viewer.png) showing a synthetic CT phantom and illustrative masks. The image demonstrates the interface. It contains no patient study or model evaluation.
