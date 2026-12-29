import matplotlib.pyplot as plt
from verify import load, certificate, lower, chronological

pair = load()[4],load()[3]
n,b = zip(*chronological(pair))
w = certificate(pair)
fig,ax = plt.subplots(figsize=(8,4))
ax.step(n,list(map(float,b)),where='post',label='Chronological',color='#224775')
ax.axhline(1,ls='--',color='#98600e',label='Required margin')
ax.scatter(len(w),float(lower(w)),color='#00826e',s=70,label='Fixed certificate',zorder=5)
ax.annotate('9 reports · 1.9 million',(9,1.9),xytext=(10,3),color='#006454')
ax.set(xlabel='Reports acquired',ylabel='Lower bound (million revolutions)',ylim=(-20,5))
ax.set_title('Bearing fatigue: when does the bound exceed one million?',loc='left')
ax.legend(frameon=False,loc='lower right')
ax.spines[['top','right']].set_visible(False)
fig.tight_layout()
fig.savefig('bounds.png',dpi=190)
