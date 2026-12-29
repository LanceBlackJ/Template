"""Rebuild Prism charts from CSVs. Default writes only charts/rendered.
Use --data DIRECTORY for your own CSVs, which render into charts/live.
"""
from pathlib import Path
import argparse
import csv
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.ticker import MaxNLocator
ROOT=Path(__file__).resolve().parent
def rows(folder,stem):
    with (folder/(stem+'.csv')).open(encoding='utf-8-sig',newline='') as f:
        data=list(csv.reader(f))
    if len(data)<2 or not data[0] or any(len(row)!=len(data[0]) for row in data):
        raise ValueError(f'{stem}: expected a rectangular CSV with headers')
    return data[0],data[1:]
def numbers(data):
    a=np.array(data,dtype=float)
    if not np.isfinite(a).all():
        raise ValueError("Non-finite value")
    return a
def lab(ax,caption):ax.set_xlabel(caption,labelpad=5)
def theme(dark):
    global ink,muted,grid,pink,blue,teal,purple,neutral
    if dark:
        ink,muted,grid,pink,blue,teal,purple,neutral=('#F9F8FF','#E6E9FF','#464D72','#FF8CC8','#7DAEFF','#65E6E1','#BFA6FF','#C3C9EC')
    else:
        ink,muted,grid,pink,blue,teal,purple,neutral=('#171A40','#33385A','#E3E3F0','#B01C64','#336ABE','#007D81','#6840CB','#8B91AC')
    mpl.rcParams.update({'axes.labelcolor':muted,'axes.edgecolor':grid,'text.color':ink,
        'grid.color':grid,'xtick.color':muted,'ytick.color':muted,'axes.spines.left':False,
        'axes.spines.bottom':False,'font.size':14.8,'axes.labelsize':15,'xtick.labelsize':14.8,'ytick.labelsize':14.8,'xtick.major.size':0,'ytick.major.size':0,
        'savefig.transparent':True,'figure.facecolor':'none','axes.facecolor':'none'})
def matrix(folder,name,dark):
    header,rr=rows(folder,name)
    labels=header[1:];ylabels=[r[0] for r in rr]
    x=numbers([r[1:] for r in rr])
    if x.shape[0]<2 or x.shape[1]<2: raise ValueError(name+' must have 2+ rows and columns')
    isconf=name=='confusion'
    if isconf:
        if labels!=ylabels or (x<0).any() or (x!=np.floor(x)).any() or (x.sum(1)==0).any():
            raise ValueError('confusion: use matching classes and nonnegative counts with positive row totals')
        normalized=x/x.sum(1,keepdims=True)
    else:
        x=x-x.max(axis=1,keepdims=True)
        normalized=np.exp(x)/np.exp(x).sum(axis=1,keepdims=True)
    assert np.allclose(normalized.sum(axis=1),1)
    fig,ax=plt.subplots(figsize=(4.55,3.85))
    cmap=LinearSegmentedColormap.from_list('prism',
        ['#171C42','#433C8E','#9E6BDD','#F49DCD','#FFEBCF'] if dark else
        ['#F0F2FD','#C7D6FE','#9F91EC','#7457D0','#432CA1'])
    ax.imshow(normalized,vmin=0,vmax=1,cmap=cmap,aspect='equal')
    ax.grid(False)
    for sp in ax.spines.values():sp.set_visible(False)
    ax.set_xticks(np.arange(len(labels)),labels)
    ax.set_yticks(np.arange(len(ylabels)),ylabels)
    ax.xaxis.tick_top()
    ax.tick_params(pad=6)
    for (i,j),v in np.ndenumerate(normalized):
        r,g,b,_=cmap(v)
        lum=sum(w*((c/12.92) if c<.04045 else ((c+.055)/1.055)**2.4) for c,w in zip((r,g,b),(.2126,.7152,.0722)))
        ax.text(j,i,str(int(x[i,j])) if isconf else f'{v:.2f}',ha='center',va='center',
            color='#0B1033' if lum>.19 else 'white',weight='bold' if i==j else 'normal',
            fontsize=min(15,73/max(normalized.shape)))
    for i in np.arange(.5,len(labels)-.5):ax.axvline(i,color='#101434' if dark else 'white',lw=1.8)
    for i in np.arange(.5,len(ylabels)-.5):ax.axhline(i,color='#101434' if dark else 'white',lw=1.8)
    return fig,({'Accuracy':f'{100*x.trace()/x.sum():.2f}','Samples':str(int(x.sum()))} if isconf else {})
def lines(folder):
    names,rr=rows(folder,'loss')
    x,train,val=numbers(rr).T
    if len(x)<2 or not (np.diff(x)>0).all(): raise ValueError('loss: epochs must increase')
    fig,ax=plt.subplots(figsize=(6.35,3.3))
    ax.plot(x,train,label=names[1],color=teal,lw=2.65)
    ax.plot(x,val,label=names[2],color=pink,lw=2.65,ls=(0,(5,2)))
    i=val.argmin()
    ax.vlines(x[i],min(train.min(),val.min()),val[i],lw=1,colors=muted,ls=':')
    ax.scatter([x[i]],[val[i]],s=85,facecolors=pink,edgecolors=ink,linewidths=1.4,zorder=4)
    ax.xaxis.set_major_locator(MaxNLocator(6,integer=True))
    ax.yaxis.set_major_locator(MaxNLocator(5))
    ax.margins(x=.02,y=.12)
    ax.legend(ncol=2,loc='lower left',bbox_to_anchor=(0,1.005),borderaxespad=0,fontsize=14.4)
    ax.set_ylabel('Loss');lab(ax,names[0])
    return fig,{'MinLoss':f'{val[i]:.3f}','MinEpoch':f'{x[i]:g}'}
def bars(folder):
    names,rr=rows(folder,'ablation')
    labels=[r[0] for r in rr]
    values=numbers([r[1] for r in rr])
    if (values<0).any() or (values>100).any():raise ValueError('ablation: score must be in [0,100]')
    fig,ax=plt.subplots(figsize=(6.0,3.15))
    yy=np.arange(len(values))
    ax.grid(False);ax.grid(True,axis='x')
    ax.barh(yy,values,color=[purple]+[neutral]*(len(values)-1),height=.53)
    ax.set_yticks(yy,labels);ax.invert_yaxis()
    ax.set_xlim(0,111);ax.set_xticks(range(0,101,25))
    for i,v in enumerate(values):
        ax.text(v+1.2,i,f'{v:.1f}',va='center',fontsize=14.1,color=purple if i==0 else ink,weight='bold')
    lab(ax,names[1])
    return fig,{'FullScore':f'{values[0]:.1f}'}
def compare(folder):
    names,rr=rows(folder,'models')
    labels=[r[0] for r in rr]
    x,y=numbers([r[1:] for r in rr]).T
    if (x<0).any() or (y<0).any() or (y>100).any():raise ValueError('models: nonnegative latency and accuracy in [0,100] required')
    fig,ax=plt.subplots(figsize=(6.2,3.65))
    ax.grid(True);ax.margins(x=.17,y=.2)
    ax.set_xlabel(names[1]);ax.set_ylabel(names[2])
    ax.xaxis.set_major_locator(MaxNLocator(5))
    ax.yaxis.set_major_locator(MaxNLocator(5))
    for i,(u,v,label) in enumerate(zip(x,y,labels)):
        c=[pink,teal,blue,purple,neutral][i%5]
        ax.scatter(u,v,marker='*' if i==0 else ['o','D','^','s','v','p','X'][(i-1)%7],c=c,s=240 if i==0 else 86,zorder=4,edgecolors=ink,lw=.7)
        align=1 if u<=(x.min()+x.max())*.5 else -1
        ax.annotate(label,(u,v),xytext=(9*align,6),textcoords='offset points',
            color=ink,fontsize=13.4,weight='bold',ha='left' if align>0 else 'right')
    return fig,{'TopScore':f'{y.max():.1f}'}

def inspect_fields(folder,dark):
    ref=numbers(np.loadtxt(folder/'reference.csv',delimiter=',',ndmin=2))
    pred=numbers(np.loadtxt(folder/'estimate.csv',delimiter=',',ndmin=2))
    if pred.shape!=ref.shape or min(pred.shape)<2:raise ValueError('Fields require two equally sized grids')
    delta=abs(pred-ref)
    cmap=LinearSegmentedColormap.from_list('field',['#111635','#223A83','#7061D8','#CE76E5','#FF97B9','#FFEDCC'])
    low,high=min(ref.min(),pred.min(),0),max(ref.max(),pred.max(),delta.max())
    if high==low:high=low+1
    fig,axs=plt.subplots(1,3,figsize=(11.2,2.74),gridspec_kw={'wspace':.058})
    for ax,a in zip(axs,[ref,pred,delta]):
        ax.grid(False); ax.set_axis_off()
        im=ax.imshow(a,vmin=low,vmax=high,cmap=cmap,interpolation='nearest',aspect='auto')
    cbar=fig.colorbar(im,ax=axs,orientation='horizontal',pad=.12,shrink=.54,aspect=52)
    cbar.outline.set_visible(False)
    cbar.ax.tick_params(labelsize=12.6)
    return fig,{'MAE':f'{delta.mean():.4g}'}
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--data',type=Path,help='Directory containing CSVs or a subset')
    args=parser.parse_args()
    folder=args.data.resolve() if args.data else ROOT/'demo'
    dest=ROOT/('live' if args.data else 'rendered')
    if args.data and folder==(ROOT/'demo').resolve():parser.error('Run without --data for demonstration files')
    dest.mkdir(exist_ok=True)
    if args.data:(dest/'values.tex').write_text('% Waiting for a successful export.\n',encoding='utf8')
    stems=[s for s in ['attention','loss','ablation','confusion','models'] if (folder/(s+'.csv')).is_file()]
    if any((folder/f).exists() for f in ['reference.csv','estimate.csv']):stems.append('inspection')
    if not stems:parser.error('No matching CSV input')
    results={}
    with plt.style.context(str(ROOT/'prism.mplstyle')):
        for variant in ['day','night']:
            theme(variant=='night')
            for stem in stems:
                if stem=='inspection':fig,stats=inspect_fields(folder,variant=='night')
                elif stem in ('attention','confusion'):fig,stats=matrix(folder,stem,variant=='night')
                else:fig,stats={'ablation':bars,'loss':lines,'models':compare}[stem](folder)
                path=dest/(stem+'-'+variant+'.pdf')
                fig.savefig(path,transparent=True,pad_inches=.08,metadata={'Title':stem+' / '+variant})
                plt.close(fig)
                results.update(stats)
    results.update({'Chart'+stem:'1' for stem in stems})
    (dest/'values.tex').write_text('\n'.join(r'\def\Prism'+k+'{'+v+'}' for k,v in results.items())+'\n',encoding='utf8')
    print(dest,results)
if __name__=='__main__':main()
