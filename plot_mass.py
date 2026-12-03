from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
r=np.linspace(0.001,.96,650)
f=9*(90*r-72)/(72*(1-r))
g=-16*(3262*r*r+397*r-1391)/(693*(5*r+4)*(1-r))
j=2*(6308*r*r-331*r-4681)/(253*(1-r)*(5*r+4))
cross=(27*np.sqrt(24950409)-4745)/181384
kappa=5098/385-6*np.sqrt(24950409)/4235
fig,ax=plt.subplots(figsize=(6.35,2.55),layout='constrained')
for spine in ('top','right'):
    ax.spines[spine].set_visible(False)
ax.plot(r,f,color='#999999',lw=1.2,ls=':',label='Uniform radius')
ax.plot(r,g,color='#26746c',lw=2,ls='--',label='Transverse shape average')
ax.plot(r,j,color='#754567',lw=2,label='Mixed size and shape')
ax.axhline(-kappa,color='#986822',ls=':',lw=1.45)
ax.axvline(cross,color='#94908a',lw=.75)
ax.annotate('−6.16476',(.965,-kappa),xytext=(-50,4),textcoords='offset points',color='#82551b',fontsize=9)
ax.set(xlabel='Electric / magnetic flux energy,  $r$',ylabel=r'Bound on $m_{\min}^2/H^2$',xlim=(0,1),ylim=(-18,10))
ax.yaxis.set_major_locator(MultipleLocator(5))
ax.grid(axis='y',alpha=.14)
ax.legend(loc='upper left',frameon=True,facecolor='white',edgecolor='none',framealpha=.96,fontsize=8)
fig.savefig(Path(__file__).with_name('mass_bounds.pdf'))
