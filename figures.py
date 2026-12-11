from pathlib import Path
from fractions import Fraction as F
import csv,json, numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
D=Path(__file__).parent; P=D/'figs';P.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.titlesize':10,'axes.labelsize':9,'axes.spines.top':False,'axes.spines.right':False,'savefig.facecolor':'white','figure.facecolor':'white','axes.facecolor':'white'})
blue='#1B527F'; green='#217B5B'; red='#AD3939'; dark='#213447'; gray='#707983'
def save(fig,name):fig.savefig(P/name,dpi=1200,bbox_inches=None,pad_inches=.04);plt.close(fig)
# Figure 1: route map (explicit dependency, not a progress bar)
fig,ax=plt.subplots(figsize=(6.2,4.0));ax.set(xlim=(0,10),ylim=(0,10));ax.axis('off')
def box(x,y,w,h,lab,col,fc='white'):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.08,rounding_size=.12',ec=col,fc=fc,lw=1.25));ax.text(x+w/2,y+h/2,lab,ha='center',va='center',fontsize=8.4,color=dark)
def arrow(x1,y1,x2,y2,col=gray,ls='-'):ax.annotate('',(x2,y2),(x1,y1),arrowprops=dict(arrowstyle='-|>',color=col,lw=1.2,linestyle=ls,shrinkA=2,shrinkB=2))
ax.text(.1,9.65,'A  Linearized amplification',color=blue,weight='bold',fontsize=10)
ax.text(5.35,9.65,'B  Nonlinear breakdown',color=blue,weight='bold',fontsize=10)
box(.1,8.1,2.2,1.1,'α: spectral\nreduction',green);box(2.5,8.1,2.2,1.1,'β: return\nseparation',green)
box(.1,6.6,2.2,1.0,'γ: cone /\nquasimode',blue);box(2.5,6.6,2.2,1.0,'δ: integrated\nverification',blue)
box(.1,4.7,4.6,1.15,'Spectral transfer + uniform windows\nGeneralized background, N large',green,'#F2F8F4')
arrow(1.2,8.1,1.2,5.85);arrow(3.6,8.1,3.6,5.85)
box(.1,2.85,4.6,1.15,'Original N = 1 problem\npositive winding / uniform gain open',red,'#FCF3F3');arrow(2.4,4.7,2.4,4.0,red,'--')
box(5.35,8.1,4.5,1.1,'B1: nonzero exact profile\nexclusions and criteria only',red,'#FCF3F3')
box(5.35,6.35,4.5,1.1,'B2: solenoidal localization\nlemma under decay assumptions',green,'#F2F8F4')
box(5.35,4.6,4.5,1.1,'B3: tracking / exact covering\nconditional implication, open gate',red,'#FCF3F3')
arrow(7.6,8.1,7.6,7.45);arrow(7.6,6.35,7.6,5.7)
box(5.35,2.85,4.5,1.1,'Alpöge–Buckmaster interface\nmatch profile and theorem premises',blue);arrow(7.6,4.6,7.6,3.95,blue,'--')
box(3.0,.65,4.0,1.15,'Admissible finite-energy singularity\nnot certified in this work',red)
arrow(7.6,2.85,6.5,1.8,red,'--');ax.text(.1,.04,'Green: analytic step in stated scope    Blue: proposed bridge    Red: unmet obligation',fontsize=7.2,color=gray)
fig.subplots_adjust(left=.02,right=.98,bottom=.04,top=.98);save(fig,'route_map.png')
# Figure 2: Schur tail bound exact conservative rational sqrt2 upper
fig,ax=plt.subplots(figsize=(6.1,3.2));Ms=np.arange(16,4097);sig=263/20000;upper=(2+16*(99/70)/sig)/(sig*(1+Ms**2));ax.loglog(Ms,upper,color=blue,lw=1.8,label='Schur-tail upper bound');ax.axhline(1,color=gray,ls='--',lw=1,label='Unit reference (not acceptance)');ax.set(xlabel='Horizontal Fourier cutoff M',ylabel='Operator-norm upper bound',title='Original axial background: compact pressure-tail estimate');ax.grid(True,which='major',alpha=.2);ax.legend(frameon=False,fontsize=8);fig.tight_layout();save(fig,'schur_tail.png')
# Figure 3: Gaussian certified radii, example and cases
with open(D/'gaussian.csv') as f: data=list(csv.DictReader(f))
fig,ax=plt.subplots(figsize=(6.1,3.35));etas=[0,.125,.25,.5];names=[('1','0',1,green,'A=1, B=0'),('1','1/2',1,blue,'A=1, B=1/2, m=1'),('1','1/2',3,red,'A=1, B=1/2, m=3')]
for A,B,m,c,label in names:
    rr=[float(F(t['r'])) for t in data if t['A']==A and t['B']==B and int(t['m'])==m]
    ax.plot(etas,rr,'o-',lw=1.8,ms=4,color=c,label=label)
ax.set(xlabel='Frequency half-width η',ylabel='Certified gradient-space radius',title='Joint profile–frequency exclusion (exact rational decisions)');ax.grid(alpha=.22);ax.legend(frameon=False,fontsize=8,loc='best');fig.tight_layout();save(fig,'gaussian_radii.png')
fig,ax=plt.subplots(figsize=(6.1,3.2));ok=[];bad=[]
for e in ['0','1/8','1/4','1/2']:
    sub=[x for x in data if x['eta']==e];ok.append(sum(x['pass_gate']=='True' for x in sub));bad.append(len(sub)-ok[-1])
xx=np.arange(4);ax.bar(xx,ok,color=green,label='Strict exclusion margin');ax.bar(xx,bad,bottom=ok,color=red,label='Not certified by this test');ax.set_xticks(xx,['0','1/8','1/4','1/2']);ax.set_ylim(0,57);ax.set(xlabel='Frequency half-width η',ylabel='Prescribed templates (count)',title='49 templates × 4 frequency intervals');ax.legend(frameon=False,fontsize=8);ax.grid(axis='y',alpha=.2);fig.tight_layout();save(fig,'gaussian_counts.png')
# Figure 5: exact harmonic closure inherited records; labels not extrapolation
fig,ax=plt.subplots(figsize=(6.1,3.2));j=np.arange(4);counts=[24,405,1396,3366];ax.semilogy(j,counts,'o-',color=blue,lw=1.8);ax.set_xticks(j);ax.set(xlabel='Formal exterior order j',ylabel='Recorded monomial count (log scale)',title='Growth of the protected formal dictionary');ax.grid(alpha=.23);[ax.annotate(str(v),(i,v),xytext=(4,5),textcoords='offset points',fontsize=8) for i,v in enumerate(counts)];fig.tight_layout();save(fig,'formal_growth.png')
# Figure 6: exact block models
fig,ax=plt.subplots(figsize=(6.1,2.9));vals=[96,40,24];lab=['Crude bound\npositive','Additional\nblock certificates','Block gate\ninconclusive'];ax.bar(range(3),vals,color=[blue,green,red],width=.6);ax.set_xticks(range(3),lab);ax.set_ylim(0,110);ax.set_ylabel('Constructed cases');ax.set_title('Exact arithmetic replay: 160 bordered model systems');ax.grid(axis='y',alpha=.2);[ax.text(i,v+2,str(v),ha='center',color=dark,weight='bold') for i,v in enumerate(vals)];fig.tight_layout();save(fig,'block_counts.png')
# Figure 7: scaled recurrence conceptual values actual mathematical identity
fig,ax=plt.subplots(figsize=(6.1,3.05));n=np.arange(13);l=.5;ax.plot(n,l**(-n/2),color=green,marker='o',ms=3,lw=1.7,label='Physical local gradient lower bound / c₀');ax.plot(n,l**n,color=blue,marker='s',ms=3,lw=1.7,label='Physical radius / H₀');ax.set_yscale('log');ax.set(xlabel='Reset number n',ylabel='Normalized factor',title='Conditional scaling implication, λ = 1/2');ax.grid(alpha=.2);ax.legend(frameon=False,fontsize=7.6);fig.tight_layout();save(fig,'reset_scaling.png')
