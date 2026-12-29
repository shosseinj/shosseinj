"""Profile figures. Pass the parent of the forecasting and thermal project checkouts."""
from pathlib import Path
import sys
import matplotlib.pyplot as plt
from matplotlib import colors
from matplotlib.patches import Rectangle, FancyBboxPatch, PathPatch
from matplotlib.path import Path as Curve
import pandas as pd
import numpy as np

out = Path(__file__).parent
root = Path(sys.argv[1])
ink, grey, violet, warm = "#232334", "#575668", "#514099", "#b34019"
plt.rcParams.update({"font.family":"DejaVu Sans", "font.size":11,
    "xtick.color":grey,"ytick.color":grey,"text.color":ink,
    "axes.labelcolor":grey,"axes.spines.top":False,"axes.spines.left":False,
    "axes.spines.right":False,"axes.spines.bottom":False,
    "xtick.major.size":0, "ytick.major.size":0,"axes.titlecolor":ink})


def save(fig, name):
    fig.savefig(out / (name+'.png'), dpi=174, facecolor='white')
    plt.close(fig)


def electricity():
    frame = pd.read_csv(root / 'probabilistic-load-forecasting/spiking/forecasts.csv',
                        parse_dates=['date']).set_index('date')
    peak = frame.Wh.idxmax()
    day = frame.loc[peak.strftime('%Y-%m-%d')]
    assert len(frame) == 672 and len(day) == 24 and peak.hour == 16
    matrix = frame.assign(hour=frame.index.hour, day=frame.index.normalize()).pivot(
        columns='day', index='hour',values='Wh') / 1000
    assert matrix.count().sum()==len(frame)
    fig = plt.figure(figsize=(11.2,3.55))
    a=fig.add_axes([.072,.19,.395,.63])
    b=fig.add_axes([.564,.19,.41,.63])
    a.set_title('Household appliance use',loc='left',weight='bold',pad=19,fontsize=14)
    b.set_title('Peak day  /  26 May',loc='left',weight='bold',pad=19,fontsize=14)
    pal=colors.LinearSegmentedColormap.from_list('load',
        ['#141032','#302061','#6544a2','#aa538d','#ed805d','#ffcd70','#fff6bf'])
    pal.set_bad('#f1f0f3')
    a.imshow(matrix.to_numpy(),origin='lower',aspect='auto',interpolation='nearest',
               norm=colors.PowerNorm(.62,vmin=.2,vmax=3),cmap=pal,extent=(0,29,0,24))
    a.set_yticks([0,6,12,18,24],['00h','06h','12h','18h','24h'])
    a.set_xticks([.5,8.5,15.5,22.5,27.5],['29 Apr','7 May','14','21','26'])
    a.add_patch(Rectangle((27,0),1,24,fill=False,lw=1.2,ec='white',clip_on=False))
    a.tick_params(pad=7)
    a.text(.0,-.249,'0.2',transform=a.transAxes,fontsize=10,color=grey)
    a.text(.485,-.249,'3 kWh',transform=a.transAxes,fontsize=10,color=grey)
    grad=fig.add_axes([.111,.031,.144,.024])
    grad.imshow(np.linspace(0,1,100)[None,:],cmap=pal,aspect='auto')
    grad.axis('off')
    a.text(1,-.249,'2016',transform=a.transAxes,ha='right',color=grey,fontsize=10)
    hours=day.index.hour
    b.set_xlim(-.15,23.2)
    b.set_ylim(0,3.13)
    b.set_yticks([0,1,2,3],['0','1','2','3'])
    b.set_xticks([0,6,12,18,23],['00h','06h','12h','18h','23h'])
    b.tick_params(pad=6)
    b.grid(axis='y',color='#e0dee6',linewidth=.75)
    b.text(-.04,1.08,'kWh',color=grey,fontsize=10,transform=b.transAxes,ha='right')
    b.plot(hours,day.Wh/1000,lw=2.2,c=violet,label='Meter')
    b.plot(hours,day['LIF-skip_13']/1000,lw=2,c=warm,ls=(0,(4,2)),label='Spiking forecast')
    for key,c in [('Wh',violet),('LIF-skip_13',warm)]:
        b.scatter(16,day.at[peak,key]/1000,s=39,color=c,zorder=3,edgecolors='white',lw=1)
    b.legend(loc='upper left',bbox_to_anchor=(0,1),frameon=False,borderaxespad=.25,fontsize=10.4)
    b.text(1,-.249,'One hour ahead  ·  Seed 13',transform=b.transAxes,color=grey,ha='right',fontsize=10)
    save(fig,'household')


def video():
    fig=plt.figure(figsize=(11.2,2.38))
    a=fig.add_axes([0,0,1,1],xlim=(0,1120),ylim=(0,238))
    a.axis('off')
    def connect(x,y,x1,y1,color,weight=2.5):
        d=(x1-x)*.47
        path=Curve([(x,y),(x+d,y),(x1-d,y1),(x1,y1)],
                   [Curve.MOVETO,Curve.CURVE4,Curve.CURVE4,Curve.CURVE4])
        a.add_patch(PathPatch(path,lw=weight,fc='none',ec=color))
    def box(x,y,w,h,edge,bg='white',radius=3):
        a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={radius}',lw=1.3,ec=edge,fc=bg))
    def label(x,y,t,col=ink,size=11,bold=False):
        a.text(x,y,t,color=col,ha='center',va='center',fontsize=size,
               weight='bold' if bold else 'normal')
    for x,t in [(91,'RTSP inputs'),(559,'Shared GPU batch'),(1020,'WebRTC')]:
        label(x,210,t,size=13,bold=True)
    for i,c in enumerate([violet,"#057969",warm]):
        y=160-i*56
        j=126-i*22
        connect(164,y,338,j,c)
        connect(783,j,944,y,c)
        label(64,y,'Camera '+chr(65+i),size=10.7)
        box(119,y-13,45,26,c)
        a.plot([126,137,147,157],[y-5,y+4,y-4,y+2],c=c,lw=1.35)
        box(944,y-14,50,28,c)
        a.add_patch(Rectangle((956+i*6,y-8),13,16,lw=1.15,ec=c,fc='none'))
        label(1050,y,'View '+chr(65+i),size=10.7)
    box(337,54,446,100,'#d7d4e5','#f6f5fa',8)
    for x,t,u in [(402,'Batch','nvstreammux'),(555,'Inference','nvinfer'),(706,'Overlay','nvdsosd')]:
        label(x,116,t,size=12,bold=True)
        label(x,88,u,grey,10.5)
    for x in [466,630]:
        a.annotate('',xy=(x+16,107),xytext=(x-16,107),arrowprops={'arrowstyle':'->','lw':1.4,'color':grey})
    label(251,27,'Decode',grey,10.8)
    label(858,27,'Split + encode',grey,10.8)
    save(fig,'streams')


def room():
    path = root / 'building-thermal-identification/twin'
    basic, gated = [pd.read_csv(path / name) for name in ('ordinary.csv','gated.csv')]
    fig=plt.figure(figsize=(11.2,2.95))
    a=fig.add_axes([.063,.17,.89,.615])
    assert np.array_equal(basic.fault,gated.fault)
    fault=basic.step[basic.fault]/2
    a.axvspan(fault.min(),fault.max()+.5,color='#f5e5d8',zorder=0)
    a.set_title('Room temperature (°C)',size=13.2,weight='bold',loc='left',pad=19)
    a.set_xlim(0,72)
    a.set_ylim(19,23.05)
    a.set_xticks(np.arange(0,73,12),[f'{i} h' for i in np.arange(0,73,12)])
    a.set_yticks([19,20,21,22,23])
    a.tick_params(pad=7)
    a.grid(axis='y',color='#d9d9e3',linewidth=.65)
    a.plot(basic.step/2,basic.true_C,c=warm,lw=2.2,label='Kalman filter')
    a.plot(gated.step/2,gated.true_C,c=violet,lw=2.2,label='With fault screening')
    a.text(fault.min()+6,22.58,'Sensor bias',ha='center',color='#73371e',fontsize=10.5)
    a.text(fault.min()+6,22.15,'+2.5 °C',ha='center',color='#73371e',fontsize=10.5)
    a.legend(loc='lower right',ncol=2,frameon=False,bbox_to_anchor=(1.01,1.08))
    save(fig,'heating')


if __name__=='__main__':
    room()
    electricity()
    video()
