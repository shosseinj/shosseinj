"""Redraw the figure from the bundled tables."""
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

HERE = Path(__file__).resolve().parent
TEAL, NAVY, COPPER = '#087768', '#183450', '#b74922'
plt.rcParams.update({'svg.fonttype':'none', 'svg.hashsalt':'research',
                     'font.family':'DejaVu Sans', 'font.size':10,
                     'axes.spines.top':False, 'axes.spines.right':False,
                     'axes.spines.left':False, 'axes.edgecolor':'#cbd5df',
                     'axes.labelcolor':NAVY, 'text.color':NAVY,
                     'xtick.color':NAVY, 'ytick.color':NAVY})

df = pd.read_csv(HERE/'summary.csv')
fig,ax=plt.subplots(figsize=(9,3.3))
fig.subplots_adjust(left=.09,right=.96,bottom=.18,top=.75)
for (name,rows),color,offset in zip(df.groupby('policy',sort=False),[NAVY,COPPER,TEAL],[-.22,0,.22]):
    for i,val in enumerate(rows.gap_pp):
        ax.bar(i+offset,val,.19,color=color,label=name if not i else None)
        ax.text(i+offset,val+.35,f'{val:.1f}',ha='center',color=color,weight='bold')
        if val==0:
            ax.plot(i+offset,0,'o',color=color,clip_on=False,zorder=3)
ax.set(xticks=[0,1,2],xticklabels=['5% capacity','10% capacity','20% capacity'],
       ylim=(0,13.8),ylabel='Percentage points')
ax.grid(axis='y',color='#e4eaee')
ax.set_axisbelow(True)
ax.set_title("Mean absolute selection-rate gap",loc='left',weight='bold',fontsize=14,pad=30)
ax.legend(frameon=False,loc='lower left',bbox_to_anchor=(-.02,.985),ncol=3)

fig.savefig(HERE/'comparison.svg', metadata={'Date':None})
