"""Rebuild two portfolio figures from local checkouts of the research projects.

Run the spiking benchmark first to regenerate the seed-13 LIF-skip weights.
Pass the directory containing the three checkouts as the only argument.
"""
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(sys.argv[1]).resolve()
OUT = Path(__file__).parent
LOAD = ROOT / 'probabilistic-load-forecasting'
sys.path.insert(0, str(LOAD / 'spiking'))
import torch
from benchmark import Forecaster, TEST, windows

plt.rcParams.update({'svg.fonttype': 'none', 'svg.hashsalt': 'profile',
                     'font.family': 'DejaVu Sans', 'font.size': 11,
                     'axes.spines.top': False, 'axes.spines.bottom': False,
                     'axes.spines.left': False, 'axes.spines.right': False,
                     'xtick.major.size': 0, 'ytick.major.size': 0})


def save(fig, name):
    fig.savefig(OUT / (name + '.svg'), metadata={'Date': None})
    plt.close(fig)


@torch.inference_mode()
def load_profile():
    """Each column uses the final hidden state of one 24-hour rolling window."""
    data = pd.read_csv(LOAD / 'hourly.csv')
    x, _, mu, sd, _ = windows(data.Wh.to_numpy(dtype=float))
    model = Forecaster("LIF-skip")
    model.load_state_dict(torch.load(LOAD / "spiking/weights/LIF-skip.pt",
                                     map_location='cpu', weights_only=True))
    model.eval()
    out, z = model(x[-TEST:], activity=True)
    ref = pd.read_csv(LOAD / "spiking/forecasts.csv", parse_dates=['date'])
    prediction = np.expm1(out.numpy()*sd + mu).clip(min=0)
    np.testing.assert_allclose(prediction, ref["LIF-skip_13"], atol=.001, rtol=1e-5)
    # First full week starting at midnight.
    start = int(ref.index[ref.date.dt.hour == 0][0])
    idx = slice(start, start + 168)
    dates = ref.date.iloc[idx]
    t = np.arange(168)
    bg, white, muted = '#0c2033', '#f4f9ff', '#adc5d8'
    mint, orange = '#65e2ca', '#ffb378'
    fig = plt.figure(figsize=(11, 3.64), facecolor=bg)
    fig.text(.033, .872, 'One week of hourly forecasts', weight='bold', fontsize=17, color=white)
    fig.text(.967, .879, dates.iloc[0].strftime('%d %b') + ' – ' + dates.iloc[-1].strftime('%d %b %Y'),
             color=muted, fontsize=11, ha='right')
    ax = fig.add_axes([.09, .43, .875, .32], facecolor=bg)
    sp = fig.add_axes([.09, .143, .875, .216], facecolor=bg)
    for a in (ax, sp):
        a.set_xlim(-.5, 167.5)
        for j in range(0, 169, 24):
            a.axvline(j-.5, color='#2c465c', lw=.85, zorder=0)
        a.tick_params(colors=muted, labelsize=10, pad=6)
    ax.set_ylim(0, 3100)
    ax.set_yticks([0, 1000, 2000, 3000], ['0', '1', '2', '3'])
    ax.set_xticks([])
    ax.set_ylabel('kWh', color=muted, rotation=0, labelpad=19, va='center')
    ax.grid(axis='y', color='#203b51', lw=.7)
    ax.fill_between(t, ref.Wh.iloc[idx].to_numpy(), color=mint, alpha=.1)
    ax.plot(t, ref.Wh.iloc[idx], color=mint, lw=1.6, label='Meter')
    ax.plot(t, prediction[idx], color=orange, lw=1.4, label='LIF + shortcut')
    ax.legend(loc='upper right', bbox_to_anchor=(1, 1.33), ncol=2, frameon=False,
              labelcolor=white, fontsize=10, borderaxespad=0)
    sp.set_xticks(np.arange(12, 168, 24), dates.iloc[::24].dt.strftime('%a'))
    sp.set_yticks([0, 15], ['1', '16'])
    sp.set_ylim(-.5, 15.5)
    sp.set_ylabel('Unit', color=muted, rotation=0, labelpad=15, va='center')
    col, unit = np.where(z[idx, -1].numpy() > .5)
    sp.vlines(col, unit-.36, unit+.36, color=mint, lw=1.65)
    fig.text(.09, .036, 'Each tick marks a spike at the final step of a 24-hour input window.',
             color=muted, fontsize=10)
    fig.text(.965, .036, 'Seed 13', ha='right', color=muted, fontsize=10)
    save(fig, 'load-and-spikes')


def control():
    ink, sea, clay, grey = '#142e46', '#007468', '#b24d25', '#52687b'
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 3.25))
    fig.subplots_adjust(left=.063, bottom=.23, top=.7, right=.97, wspace=.23)
    for ax, title in zip([a,b], ['Grid imports  (kW)', 'Room temperature  (°C)']):
        ax.set_title(title, loc='left', color=ink, fontsize=14, fontweight='bold', pad=38)
        ax.tick_params(colors=grey, labelsize=10, pad=6)
        ax.grid(axis='y', color='#e1e9ed', lw=.8)
        ax.set_axisbelow(True)
    day = ROOT / 'building-microgrid-mpc/results'
    for k, label, c in [('cost', 'Cost minimum', clay), ('limited', '8 kW limit', sea)]:
        df = pd.read_csv(day / (k+'.csv'))
        a.stairs(df.grid_kW.to_numpy(), np.arange(25), label=label, color=c, lw=2, baseline=None)
    a.set(xlim=(0,24), ylim=(0,13), xticks=np.arange(0,25,6), yticks=[0,4,8,12])
    twin = ROOT / 'building-thermal-identification/twin'
    for k, label, c in [('ordinary','Kalman filter',clay), ('gated','With gating',sea)]:
        df = pd.read_csv(twin / (k+'.csv'))
        b.plot(df.step/2, df.true_C, color=c, label=label, lw=1.9)
    f = df.step[df.fault]
    b.axvspan(f.min()/2, (f.max()+1)/2, color='#e4ecf1', zorder=0)
    b.set(xlim=(0,72), ylim=(19,23.1), xticks=np.arange(0,73,18), yticks=np.arange(19,24))
    for ax in (a,b):
        ax.legend(loc='lower left', ncol=2, bbox_to_anchor=(0,1.04), fontsize=10,
                  labelcolor=ink, frameon=False, borderaxespad=0, borderpad=0)
    fig.text(.063,.042,'One simulated day, hourly dispatch', color=grey, fontsize=10)
    fig.text(.566,.042,'72 h simulation. Shading marks a +2.5 °C sensor bias.', color=grey, fontsize=10)
    save(fig, 'control-traces')


if __name__ == '__main__':
    torch.set_num_threads(1)
    load_profile()
    control()
