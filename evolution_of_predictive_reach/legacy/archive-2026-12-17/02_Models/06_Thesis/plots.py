import sys
sys.path.insert(0,'.')
import harvest_checks as hc
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
out=Path('lab/tex')
ink='#162F42'; teal='#006A62'; red='#AD4324'; gray='#4D6573'; grid='#D7E4E6'; greenwash='#ECF5F2'
plt.rcParams.update({'font.family':'IBM Plex Sans','font.size':9.9,'axes.titlelocation':'left','axes.titleweight':'bold','axes.titlesize':10.7,'text.color':ink,'axes.labelcolor':gray,'axes.axisbelow':True,'xtick.color':gray,'ytick.color':gray,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False,'xtick.major.size':0,'ytick.major.size':0,'pdf.fonttype':42,'mathtext.fontset':'dejavusans'})
def new():
    fig,(a,b)=plt.subplots(1,2,figsize=(7.22,2.27))
    for ax in [a,b]:
        ax.grid(axis='y',color=grid,lw=.65)
    fig.subplots_adjust(wspace=.28)
    return fig,a,b
def save(f,s):
    f.savefig(out/(s+'.pdf'),bbox_inches='tight',pad_inches=.03)
    plt.close(f)
f,a,b=new()
p=np.linspace(.5,1,1300)
R=1-hc.h2(p)
for ax,charge,title in [(a,0,'work captured per decision'),(b,25,'work remaining after costs')]:
    ax.set_title(title,pad=6)
    ax.plot(R,100*p-charge*R,c=teal,lw=2.2)
    ax.set_xlim(-.02,1.03)
    ax.set_xticks([0,.25,.5,.75,1],['0','0.25','0.50','0.75','1'])
    ax.set_xlabel('predictive bits per decision')
    for i in [.75,.90]:
        x=1-hc.h2(i);y=100*i-charge*x
        ax.scatter(x,y,fc=ink,s=23,ec='white',lw=.7,zorder=5)
        if ax==a:ax.annotate(f'{i*100:.0f}% correct',(x,y),xytext=(5,-12),textcoords='offset points',color=ink,fontsize=9)
    ax.axhline(50,lw=.6,c=grid)
a.set_ylim(48,104)
a.set_yticks([50,60,70,80,90,100])
b.set_ylim(48,83.8)
b.set_yticks([50,60,70,80])
mx=16/17;rx=1-hc.h2(mx);ymx=mx*100-rx*25
b.plot([rx,rx],[50,ymx],c=red,lw=1,ls='--')
b.scatter(rx,ymx,s=37,color=red,zorder=6,ec='white',lw=.7)
b.annotate('best at 0.677 bits',(rx,ymx),xytext=(-6,7),textcoords='offset points',ha='center',fontsize=9,color=red,weight='bold')
b.text(.73,52,'every bit\ncosts 25 units',size=8.6,color=gray)
save(f,'cue_returns')
f,a,b=new()
for ax,weights,title in [(a,{4:.8},'hidden at lag four'),(b,{1:.15,3:.25,6:.4},'mixed lags one, three and six')]:
    w=hc.harvest(weights); v=hc.vertices(w); k=np.arange(len(w))
    ax.set_title(title,pad=5);ax.set_xlim(-.15,8.1)
    ax.set_xticks(range(9));ax.set_xlabel('window depth in symbols')
    ax.fill_between(k,w,np.interp(k,v,w[v]),color='#D7EDE9')
    ax.plot(k,w,marker='o',color=ink,ms=3.8,lw=1.1,ls=(0,(3,2)),zorder=3)
    ax.plot(v,w[v],color=teal,lw=2.3,zorder=2)
    ax.scatter(v,w[v],s=25,c=teal,ec='white',lw=.6,zorder=4)
a.set_ylim(-.03,.62);a.set_yticks([0,.2,.4,.6]);a.set_ylabel('harvest bound')
b.set_ylim(-.018,.359);b.set_yticks([0,.1,.2,.3])
a.scatter([1],[.5310044/4],s=32,c=red,ec='white',lw=.8,zorder=5)
a.annotate('0.133',(1,.531/4),xytext=(1.55,.083),arrowprops=dict(arrowstyle='-',lw=0.8,color=red),color=red,fontsize=8.9)
a.annotate('string',(2.34,.531*2.34/4),xytext=(.45,.4),arrowprops=dict(arrowstyle='-',color=teal,lw=.85),fontsize=9,color=teal,weight='bold')
b.annotate('depth 3',(3,w[3]),xytext=(1.07,.272),arrowprops=dict(arrowstyle='-',color=teal,lw=.85),fontsize=9,color=teal,weight='bold')
b.annotate('depth 6',(6,w[6]),xytext=(6.14,.233),arrowprops=dict(arrowstyle='-',color=teal,lw=.85),fontsize=9,color=teal,weight='bold')
b.annotate('fixed windows',(5,w[5]),xytext=(3.15,.09),arrowprops=dict(arrowstyle='-',color=ink,lw=.85),fontsize=9,color=ink)
save(f,'window_mix')
