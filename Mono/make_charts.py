"""Build black and white charts. Run --demo for gallery data, otherwise data/live."""
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse,csv,shutil
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator, PercentFormatter
ROOT=Path(__file__).resolve().parent
mpl.rcParams.update({'font.family':'sans-serif','font.sans-serif':['Arial','Microsoft YaHei','Noto Sans CJK SC','DejaVu Sans'],
 'pdf.fonttype':42,'font.size':12.9,'axes.labelweight':'bold','axes.linewidth':1.3,'axes.spines.top':False,'axes.spines.right':False,
 'xtick.major.width':1,'ytick.major.width':1,'axes.labelpad':5,'legend.frameon':False,
 'text.color':'black','axes.edgecolor':'black','figure.facecolor':'white','axes.facecolor':'white',
 'hatch.linewidth':1.1,'savefig.pad_inches':.045,'savefig.bbox':'tight'})
def table(p,keys):
    with p.open(encoding='utf-8-sig',newline='') as f:
        rows=list(csv.DictReader(f))
    if len(rows)<2:raise ValueError(f'{p}: need at least two rows')
    a=np.array([[float(row[k]) for k in keys] for row in rows],float)
    if not np.isfinite(a).all():raise ValueError('Expected finite numbers')
    return rows,a.T
def loss(p,dark=False):
    ink,paper=('white','black') if dark else ('black','white')
    _,(x,t,v)=table(p,['epoch','train','valid'])
    if np.any(np.diff(x)<=0) or np.any(x<0) or (x!=np.floor(x)).any():raise ValueError('epochs must be increasing nonnegative integers')
    fig,ax=plt.subplots(figsize=(6,3.27))
    ax.plot(x,t,c=ink,lw=2.45,label='Train')
    ax.plot(x,v,c=ink,lw=1.88,ls=(0,(5,2.4)),label='Validation')
    i=v.argmin()
    ax.scatter(x[i],v[i],s=84,facecolor=paper,edgecolor=ink,linewidth=1.8,zorder=4)
    ax.margins(x=.01,y=.09)
    ax.legend(loc='upper right',ncols=2,handlelength=2.4,columnspacing=1.3)
    ax.set_xlabel('Epoch');ax.set_ylabel('Loss')
    ax.xaxis.set_major_locator(MaxNLocator(6,integer=True));ax.yaxis.set_major_locator(MaxNLocator(5))
    if dark:
        fig.set_facecolor(paper);ax.set_facecolor(paper)
        ax.tick_params(colors=ink)
        for spine in ax.spines.values():spine.set_color(ink)
        ax.xaxis.label.set_color(ink);ax.yaxis.label.set_color(ink)
        for text in ax.get_legend().get_texts():text.set_color(ink)
    return fig,{'MinLoss':f'{v[i]:.3f}','BestEpoch':str(int(x[i]))}
def ablation(p):
    rows,(v,)=table(p,['accuracy'])
    if (v<0).any() or (v>100).any():raise ValueError('accuracy should be 0 to 100')
    fig,ax=plt.subplots(figsize=(6.15,3.15))
    yy=np.arange(len(rows))
    bars=ax.barh(yy,v,height=.55,color='white',linewidth=1.45,edgecolor='k')
    ax.set_yticks(yy,[row['model'] for row in rows])
    ax.tick_params(axis='y',length=0,pad=7)
    ax.set_xlim(0,111);ax.set_xticks([0,25,50,75,100]);ax.invert_yaxis()
    for i,(b,u) in enumerate(zip(bars,v)):
        if i==0:b.set_facecolor('black')
        elif i==len(rows)-1:b.set_hatch('/////')
        ax.text(u+1.7,i,f'{u:.1f}',va='center',ha='left',fontweight='bold' if i==0 else 'normal')
    ax.set_xlabel('Accuracy (%)')
    return fig,{'FullAcc':f'{v[0]:.1f}','BaseAcc':f'{v[-1]:.1f}','Gain':f'{v[0]-v[-1]:+.1f}'}
def tradeoff(p):
    rows,(x,y)=table(p,['latency','accuracy'])
    if min(x)<0 or min(y)<0 or max(y)>100:raise ValueError('Expected nonnegative latency and percent accuracy')
    fig,ax=plt.subplots(figsize=(6.05,3.32))
    ax.margins(x=.16,y=.22)
    for i,(r,u,v) in enumerate(zip(rows,x,y)):
        ax.scatter(u,v,s=94 if i==0 else 64,marker='s' if i==0 else 'o',ec='k',fc='k' if i==0 else 'white',lw=1.85)
        side=1 if u<=(x.min()+x.max())/2 else -1
        ax.annotate(r['model'],(u,v),xytext=(9*side,5),textcoords='offset points',ha='left' if side==1 else 'right',
            fontsize=12.2,fontweight='bold' if i==0 else 'normal')
    ax.set_xlabel('Latency (ms)');ax.set_ylabel('Accuracy (%)')
    ax.xaxis.set_major_locator(MaxNLocator(5));ax.yaxis.set_major_locator(MaxNLocator(5))
    return fig,{}
def attention(p):
    with p.open(encoding='utf-8-sig',newline='') as f:rows=list(csv.reader(f))
    head,body=rows[0],rows[1:]
    a=np.asarray([row[1:] for row in body],dtype=float)
    if a.ndim!=2 or min(a.shape)<2 or a.shape[1]!=len(head)-1 or not np.isfinite(a).all() or (a<0).any() or not np.allclose(a.sum(1),1,atol=.001):
        raise ValueError('attention.csv requires nonnegative attention weights, each row sums to 1')
    h,w=a.shape
    fig,ax=plt.subplots(figsize=(4.9,4.4))
    ax.set_xlim(-.5,w-.5);ax.set_ylim(h-.5,-.5);ax.set_aspect('equal')
    ax.set_xticks(range(w),head[1:]);ax.set_yticks(range(h),[row[0] for row in body])
    ax.xaxis.tick_top();ax.tick_params(length=0,pad=8,labelsize=14)
    for spine in ax.spines.values():spine.set_visible(False)
    for j in range(h+1):ax.axhline(j-.5,c='k',lw=.72)
    for i in range(w+1):ax.axvline(i-.5,c='k',lw=.72)
    for (j,i),u in np.ndenumerate(a):
        if u>0:ax.add_patch(plt.Circle((i,j),.45*np.sqrt(u),facecolor='k',edgecolor='none'))
    return fig,{}
def wave():
    # Orthographic projection of evenly spaced sections of the analytic surface.
    fig=plt.figure(figsize=(12.8,7.2))
    ax=fig.add_axes([0,0,1,1]);ax.set_axis_off()
    ax.set(xlim=(0,16),ylim=(0,9))
    x=np.linspace(-7,7,600)
    for y in np.linspace(5.5,-6.1,94):
        r=np.hypot(x,y)
        z=2.67*np.exp(-.15*r*r)*np.cos(2.62*r)
        a=10.43+x+.57*y
        b=3.22+.4*y-.13*x+z
        ax.fill_between(a,b,-1,fc='white',edgecolor='none')
        ax.plot(a,b,c='k',lw=1.14,zorder=1)
    with mpl.rc_context({'savefig.bbox':None}):
        fig.savefig(ROOT/'assets/wave.pdf',pad_inches=0)
    plt.close(fig)
    for k in [1,2]:
        fig,ax=plt.subplots(figsize=(5.5,2.85))
        r=np.abs(x);v=np.exp(-.15*r*r)*np.cos(1.31*k*r)
        ax.axhline(0,color='k',lw=.85,ls=(0,(2,3)))
        ax.plot(x,v,color='k',lw=2.5)
        ax.set_xlim(-6,6);ax.set_ylim(-1.05,1.05)
        ax.set_xticks(np.arange(-6,7,2));ax.set_yticks([-1,-.5,0,.5,1])
        fig.savefig(ROOT/f'assets/profile{k}.pdf')
        plt.close(fig)
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--demo', action='store_true')
    args=parser.parse_args()
    d=ROOT/'data'/('demo' if args.demo else 'live')
    d.mkdir(exist_ok=True,parents=True)
    target=d/'values.tex'
    if not args.demo:target.write_text('% No active plots until a successful run.\n',encoding='utf8')
    else:wave()
    values={}
    with TemporaryDirectory(dir=d) as temp:
        for fn in [loss,ablation,tradeoff,attention]:
            name=fn.__name__
            p=d/(name+'.csv')
            if not p.is_file():continue
            fig,stats=fn(p)
            fig.savefig(Path(temp)/(name+'.pdf'))
            plt.close(fig)
            if name=='loss':
                dark,_=loss(p,True)
                dark.savefig(Path(temp)/'loss-black.pdf',facecolor='black')
                plt.close(dark)
            values.update(stats);values['Active'+name]='1'
        if not values:parser.error('No supported CSV in data/live. See README.md.')
        for pdf in Path(temp).glob('*.pdf'):shutil.copyfile(pdf,d/pdf.name)
    target.write_text(''.join(r'\def\Mono'+k+'{'+v+'}\n' for k,v in values.items()),encoding='utf8')
    print(values)
if __name__=='__main__':main()
