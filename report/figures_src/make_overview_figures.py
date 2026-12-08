"""Draw the architecture and report plots from saved result files.

Run from the repository root:
    python report/figures_src/make_overview_figures.py . report/figures
"""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from matplotlib.lines import Line2D

ROOT, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
BLUE, ORANGE, GRAY = '#0072B2', '#D55E00', '#64748B'
INK = '#263238'
plt.rcParams.update({'font.family':'sans-serif', 'font.sans-serif':['Arial','DejaVu Sans'],
    'font.size':8, 'axes.labelsize':8, 'xtick.labelsize':7.5, 'ytick.labelsize':8,
    'legend.fontsize':7.5, 'axes.spines.top':False, 'axes.spines.right':False,
    'pdf.fonttype':42, 'ps.fonttype':42, 'svg.fonttype':'none', 'savefig.dpi':300})

def load(path):
    return json.loads((ROOT/path).read_text(encoding='utf-8'))

def save(fig, name, svg=False):
    for ext in ['pdf','png'] + (['svg'] if svg else []):
        fig.savefig(OUT/f'{name}.{ext}', facecolor='white', bbox_inches='tight', pad_inches=0.04)
    plt.close(fig)

def architecture():
    fig,ax = plt.subplots(figsize=(6.7,3.55))
    fig.subplots_adjust(left=0,right=1,bottom=0,top=1)
    ax.set(xlim=(0,100),ylim=(0,54))
    ax.axis('off')
    def box(x,y,w,h,title,body='',color=GRAY,fill='#F6F8FA',size=7.4):
        ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.25,rounding_size=0.8',
                                  facecolor=fill,edgecolor=color,linewidth=.85))
        if body:
            ax.text(x+w/2,y+h-1.8,title,ha='center',va='top',weight='bold',fontsize=8,color=INK)
            ax.text(x+w/2,y+(h-2.5)/2,body,ha='center',va='center',fontsize=size,color=INK,linespacing=1.3)
        else:
            ax.text(x+w/2,y+h/2,title,ha='center',va='center',fontsize=size,color=INK,linespacing=1.3)
    def arrow(a,b,color=GRAY,style='-',connection=None):
        kwargs={} if connection is None else {'connectionstyle':connection}
        ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-|>',mutation_scale=8,
            linewidth=.9,color=color,linestyle=style,**kwargs))
    ax.text(1,52,'(a) Matched training supervision',fontsize=9,weight='bold',color=INK)
    box(1,43,29,6.5,'Shared training events\n+ gold state transitions')
    box(35,43,29,6.5,'Project target operations\nfor each representation')
    box(69,43,29,6.5,'SFT: separate LoRA policies\n3 seeds per arm')
    arrow((30.5,46.3),(34.5,46.3));arrow((64.5,46.3),(68.5,46.3))
    ax.plot([0,100],[41.5,41.5],color='#D9E0E5',lw=.7)
    ax.text(1,38.5,'(b) Memory updates and preference QA',fontsize=9,weight='bold',color=INK)
    box(1,16,15,17,'Dated event', 'Current\nconversation',size=7.8)
    box(22,29,17,7.5,'CRUD writer','ADD / UPDATE\nDELETE / NOOP',BLUE,'#EFF6FC',6.9)
    box(44,29,12,7.5,'Executor','Apply valid\noperations',BLUE,'#EFF6FC',6.9)
    box(61,29,17,7.5,'CRUD memory','Preference\nsentences',BLUE,'#EFF6FC',7.2)
    box(22,14,17,9,'Scope writer','ADD / REVISE\nRETIRE / NOOP',ORANGE,'#FFF4EE',6.9)
    box(44,14,12,9,'Executor','Apply valid\noperations',ORANGE,'#FFF4EE',6.9)
    box(61,14,17,9,'Scoped memory','Value / situation\nvalidity / links',ORANGE,'#FFF4EE',7.0)
    arrow((16.4,27),(21.6,32.5),BLUE)
    arrow((16.4,22),(21.6,18.5),ORANGE)
    for y,c in [(32.5,BLUE),(18.5,ORANGE)]:
        arrow((39.4,y),(43.6,y),c);arrow((56.4,y),(60.6,y),c)
    # Each policy reads its own memory at the next chronological event.
    for bottom,c in [(29,BLUE),(14,ORANGE)]:
        low=bottom-2.5
        ax.plot([69.5,69.5,30.5],[bottom-.4,low,low],lw=.8,color=c,ls=(0,(3,2)))
        arrow((30.5,low),(30.5,bottom-.4),c,style='--')
        ax.text(49,low+.35,'own memory at next event',ha='center',va='bottom',fontsize=6.6,color=c)
    box(83,35.5,16,5,'Question + date\n+ answer options',size=7.2)
    box(83,14,16,18.5,'Frozen reader','Same base model\n\nSeparate call\nfor each arm',color='#766294',fill='#F6F2FA',size=7.1)
    arrow((91,35.1),(91,33),color='#766294')
    arrow((78.4,32.5),(82.6,28.3),BLUE)
    arrow((78.4,18.5),(82.6,19.5),ORANGE)
    box(61,1.5,17,6.5,'Reference answer',size=7.3)
    box(83,1.5,16,6.5,'QA scoring','Per-arm accuracy',size=7)
    arrow((91,13.6),(91,8.4),color='#766294')
    ax.text(92,10.8,'answers',fontsize=6.4,va='center',color=GRAY)
    arrow((78.4,4.7),(82.6,4.7))
    save(fig,'report_architecture',svg=True)

def point(ax,y,entry,color,marker='o',filled=True,key='mean',size=4):
    mean=100*entry[key];lo,hi=[100*x for x in entry['ci95']]
    ax.plot([lo,hi],[y,y],color=color,lw=1.05,zorder=2)
    ax.plot(mean,y,marker=marker,ms=size,mec=color,mfc=color if filled else 'white',zorder=3)
    return mean

def chart_axes(ax,labels,limits):
    ax.set_yticks(range(len(labels)),labels)
    ax.set_ylim(len(labels)-.5,-.5)
    ax.set_xlim(*limits)
    ax.grid(axis='x',alpha=.16,zorder=0)
    ax.spines['left'].set_visible(False)
    ax.tick_params(axis='y',length=0,pad=5)

def main_results():
    data=load('results/test_p12/report.json')
    fig,ax=plt.subplots(figsize=(3.25,2.35))
    fig.subplots_adjust(left=.28,right=.98,top=.84,bottom=.22)
    rows=[('noop','Initial only'),('zero_shot','Instruction-only'),('six_shot','Instruction + 6 demos'),('sft','SFT'),('gold','Gold memory')]
    chart_axes(ax,[label for _,label in rows],(40,100))
    for i,(cond,_) in enumerate(rows):
        for arm,dy,c,m in [('crud',-.14,BLUE,'o'),('scope',.14,ORANGE,'s')]:
            e=data['accuracy'][cond][arm]['all']
            value=point(ax,i+dy,e,c,marker=m,key='accuracy')
            ax.text(100*e['ci95'][1]+1,i+dy,f'{value:.1f}',va='center',fontsize=6.8,color=c)
    ax.set_xlabel('Test QA accuracy (%)')
    fig.legend([Line2D([],[],color=BLUE,marker='o',lw=1),Line2D([],[],color=ORANGE,marker='s',lw=1)],
               ['CRUD','Scope-aware'],loc='upper center',ncol=2,frameon=False,columnspacing=1)
    save(fig,'report_main_results')

def decomposition():
    data=load('results/posthoc/dev_vs_test.json')
    fig,ax=plt.subplots(figsize=(3.25,2.05))
    fig.subplots_adjust(left=.40,right=.97,top=.79,bottom=.27)
    labels=['Overall QA gap','Gold-memory gap','Writing-loss gap']
    chart_axes(ax,labels,(-7,7))
    ax.axvline(0,color='#B8C0C7',lw=.8,zorder=1)
    for i,k in enumerate(['total','format','write']):
        for split,dy,c,filled in [('test',-.15,ORANGE,True),('dev',.15,BLUE,False)]:
            e=data['splits'][split]['by_unit']['episode']['all'][k]
            point(ax,i+dy,e,c,filled=filled)
    ax.set_xlabel('Scope-aware minus CRUD (points)')
    fig.legend([Line2D([],[],color=ORANGE,marker='o',lw=1),Line2D([],[],color=BLUE,marker='o',mfc='white',lw=1)],
               ['Test','Dev'],loc='upper center',ncol=2,frameon=False)
    save(fig,'report_reading_writing')

def readtime():
    small_a=load('results/posthoc/readtime_a_test.json')['by_unit']['episode']['all']
    small_b=load('results/posthoc/readtime_b_test.json')['sets']['sft']['by_unit']['episode']['all']
    big=load('results/posthoc/bigreader_test.json')['larger']
    big_a=big['a']['by_unit']['episode']['all']
    big_b=big['b']['sets']['sft']['by_unit']['episode']['all']
    fig,axes=plt.subplots(1,2,figsize=(6.65,2.25))
    fig.subplots_adjust(left=.17,right=.99,bottom=.23,top=.74,wspace=.9)
    for ax,rows,small,large,lim,title in [
        (axes[0],[('history','Raw history'),('sft_crud','CRUD memory'),('sft_scope','Scope memory')],small_a,big_a,(48,94),'(a) History versus memory'),
        (axes[1],[('original','Scope: original'),('compact','Scope: compact'),('sentences','Scope: sentences'),('crud','CRUD: own memory')],small_b,big_b,(77,92),'(b) Fixed memory, different displays')]:
        chart_axes(ax,[label for _,label in rows],lim)
        ax.set_title(title,loc='left',fontsize=8.3,pad=11)
        for i,(key,_) in enumerate(rows):
            for entry,dy,c,m,fill in [(small[key],-.14,GRAY,'o',False),(large[key],.14,BLUE,'s',True)]:
                point(ax,i+dy,entry,c,marker=m,filled=fill)
        ax.set_xlabel('Test QA accuracy (%)')
    fig.legend([Line2D([],[],color=GRAY,marker='o',mfc='white',lw=1),Line2D([],[],color=BLUE,marker='s',lw=1)],
               ['4B reader','30B-A3B reader'],loc='upper center',ncol=2,frameon=False)
    save(fig,'report_readtime_controls')

def attribute_column():
    data=load('results/posthoc/dev_vs_test.json')
    fig,ax=plt.subplots(figsize=(3.25,2.05))
    fig.subplots_adjust(left=.12,right=.98,top=.98,bottom=.24)
    ax.set(xlim=(-36,16),ylim=(-.35,1.85),yticks=[])
    ax.grid(axis='x',alpha=.16)
    ax.spines['left'].set_visible(False)
    ax.axvline(0,color='#B8C0C7',lw=.8)
    for split,y,c,filled in [('test',1.1,ORANGE,True),('dev',0,BLUE,False)]:
        rows=data['splits'][split]['per_family']
        xs=sorted(100*f['total'] for f in rows)
        placed=[]
        for x in xs:
            candidates=[0]+[sign*j*.065 for j in range(1,8) for sign in (1,-1)]
            dy=next((dy for dy in candidates if all(abs(x-px)>1.7 or abs(dy-py)>.06 for px,py in placed)),0)
            placed.append((x,dy))
            ax.plot(x,y+dy,marker='o',ms=3.5,mfc=c if filled else 'white',mec=c,mew=.75)
        overall=100*data['splits'][split]['by_unit']['episode']['all']['total']['mean']
        ax.plot([overall,overall],[y-.28,y+.28],color=c,lw=1.5)
        ahead=data['splits'][split]['family_spread']['scope_ahead']
        ax.text(-35.5,y+.38,f'{split.title()}: {overall:+.1f} overall; ahead on {ahead}/28 attributes',
                fontsize=7.0,va='bottom',color=INK)
    ax.set_xlabel('Scope-aware minus CRUD (points)')
    save(fig,'report_fig_attributes_column')

architecture()
main_results()
decomposition()
readtime()
attribute_column()
print('Wrote architecture and result figures as vector PDF and 300-DPI PNG; architecture also saved as SVG.')
