"""Rebuild the report graphics in this directory with python figures.py."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap
from csv import DictReader
from analysis import verify
from retention import lineage

folder=Path('figures');folder.mkdir(exist_ok=True)
fonts=font_manager.get_font_names()
plt.rcParams.update({'font.family':'IBM Plex Sans' if 'IBM Plex Sans' in fonts else 'DejaVu Sans',
'font.size':10,'text.color':'#152E42','axes.labelcolor':'#354F60','xtick.color':'#40596A','ytick.color':'#40596A','axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False,'xtick.major.size':0,'ytick.major.size':0,'axes.axisbelow':True,'pdf.fonttype':42,'axes.titlelocation':'left'})
teal='#006F68';dark='#14304A';clay='#B04D2D';lime='#8ABCAB';line='#D9E4E4';slate='#567082'
def labels(ax):
    ax.grid(axis='y',color=line,lw=.65)
def save(f,name):
    f.savefig(folder/(name+'.pdf'),bbox_inches='tight',pad_inches=.035)
    plt.close(f)
def series(name,folder='parts_runs'):
    files=list(Path(folder).glob(name+'_[0-9]*.csv'))
    return np.array([np.loadtxt(str(p),delimiter=',',skiprows=1) for p in files])
data=series('parts')
control=series('parts_off')
A=data.mean(0); t=A[:,0]
f,axes=plt.subplots(2,1,figsize=(7.1,3.62),sharex=True,gridspec_kw={'height_ratios':[1.28,1]})
ax,b=axes
for a in axes:
    labels(a);a.set_xlim(0,1200);a.set_xticks(np.arange(0,1201,200));a.axvspan(600,1200,facecolor='#F0F6F5',zorder=0)
for col,color,name in [(1,teal,'deepest active class'),(3,clay,'host mean')]:
    mid=np.median(data[:,:,col],axis=0)
    lo,hi=np.quantile(data[:,:,col],[.1,.9],axis=0)
    ax.fill_between(t,lo,hi,color=color,alpha=.14,lw=0)
    ax.plot(t,mid,lw=1.45,color=color)
    ax.text(1194,12.8 if col==1 else 5.1,name,ha='right',fontsize=9.4,weight='bold',color=color)
ax.set_ylim(-.6,14.4);ax.set_yticks([0,4,8,12]);ax.set_ylabel('bits per decision')
b.set_ylim(10,67);b.set_yticks([20,40,60]);b.set_ylabel('useful power')
for arr,color,label,pos in [(data,teal,'reinvestment on',59),(control,slate,'reinvestment off',24)]:
    # 10-time-unit observed export from the cumulative capture ledger.
    y=np.diff(arr[:,::10,12],axis=1)/(32*1000*10)
    x=t[10::10]-5
    b.plot(x,np.median(y,axis=0),lw=1.85,color=color)
    b.fill_between(x,*np.quantile(y,[.1,.9],axis=0),color=color,alpha=.14,lw=0)
    b.text(1194,pos,label,color=color,weight='bold',ha='right',fontsize=9.4)
b.set_xlabel('time in units of the natural lifetime')
f.subplots_adjust(hspace=.07)
save(f,'climb')
f,ax=plt.subplots(figsize=(7.15,2.55))
vals=np.arange(13)
color=[teal if i<12 else clay for i in vals]
net=(15.5-2-vals)/2-1
ax.bar(vals,net,color=color,width=.68)
ax.axhline(0,color=dark,lw=.8)
ax.set_xlim(-.6,12.6);ax.set_xticks(vals);ax.set_yticks([0,2,4,6])
ax.set_ylabel('surplus from one more bit')
ax.set_ylim(-1.1,6.4);labels(ax)
ax.text(12,-.44,'−0.25',color=clay,weight='bold',ha='center',va='top')
ax.text(11,.47,'+0.25',color=teal,weight='bold',ha='center')
ax.set_xlabel('current deepest matched class')
ax.text(5.6,5.48,'each success narrows the next advantage',color=teal,fontsize=10.1)
save(f,'advantage')
f,axes=plt.subplots(1,2,figsize=(7.15,2.5),gridspec_kw={'width_ratios':[1.05,1]})
a,b=axes
n=np.arange(0,14)
pop=data[:,601:,20:34].mean(1)
a.bar(n,pop.mean(0),color=[clay]+[teal]*13,width=.74)
a.errorbar(n,pop.mean(0),yerr=np.stack((pop.mean(0)-pop.min(0),pop.max(0)-pop.mean(0))),fmt='none',ecolor=dark,lw=.8)
a.set_xticks(range(0,14,2));a.set_ylim(0,4.7);a.set_ylabel('pair density');a.set_xlabel('predictive bits')
a.set_title('late population by depth',fontsize=10.6,fontweight='bold')
a.axhline(2,lw=.8,ls='--',color=slate);labels(a)
sweep=np.geomspace(10,4000,500)
for B,c in [(15.5,teal),(19.5,clay)]:
    h=[verify(S,B,24)['h'] for S in sweep]
    b.step(sweep,h,where='post',c=c,lw=1.7)
    b.text(3600,h[-1]+.7,f'B = {B}',color=c,weight='bold',fontsize=9.2,ha='right')
b.set_xscale('log');b.set_xticks([10,100,1000,4000],labels=['10','100','1,000','4,000']);b.minorticks_off()
b.set_yticks([0,4,8,12,16]);b.set_ylim(-.6,19.2);b.set_xlim(10,4000);b.set_xlabel('reinvestable supply S')
b.set_title('equilibrium depth in bits',fontsize=10.6,fontweight='bold')
labels(b);f.subplots_adjust(wspace=.28);save(f,'depth')
f,axes=plt.subplots(1,2,figsize=(7.05,2.5),gridspec_kw={'width_ratios':[1,1.2]})
a,b=axes
# Rows show receiver memory, columns show emitted word length.
n=np.arange(5,8)[None,:]; k=n.T
mat=2+13.5*2.**(-np.maximum(n-k,0))-(2+(n+k)/2)-(15.5-2-n)
a.imshow(mat,cmap=LinearSegmentedColormap.from_list('r',['#A33820','#E49E73','#EDF4F2']),vmin=-10,vmax=0,origin='lower',aspect='auto')
for i in range(3):
    for j in range(3):
        v=mat[i,j];a.text(j,i,('0' if v==0 else f'{v:g}').replace('-','−'),color='white' if v<=-6 else dark,ha='center',va='center',weight='bold',size=10)
a.set_xticks(range(3),[5,6,7]);a.set_yticks(range(3),[5,6,7]);a.set_xlabel('signal bits');a.set_ylabel('receiver bits')
a.set_title('surplus per pair',fontsize=10.5,weight='bold')
for mode,c,label in [('together',clay,'joint'),('neutral',slate,'neutral'),('separate',teal,'separate')]:
    h=lineage(mode)
    b.plot([v['time'] for v in h],[100*v['ever_lower'] for v in h],'-o',lw=1.7,ms=3.5,color=c)
    b.text(103,100*h[-1]['ever_lower'],label,color=c,va='center',fontsize=9,weight='bold')
b.set_xlim(0,148);b.set_xticks([0,25,50,75,100]);b.set_ylim(-2,52);b.set_yticks([0,10,20,30,40,50],labels=[f'{p}%' for p in (0,10,20,30,40,50)])
b.set_title('lower matched state in ancestry',fontsize=10.5,weight='bold');b.set_xlabel('time after marking')
labels(b);f.subplots_adjust(wspace=.32);save(f,'retention')
