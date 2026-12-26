import csv
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parent.parent
plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False,"font.family":"DejaVu Sans"})
colors=["#AE842D","#818F9F","#356B59","#9B4B4A"]
labels=["Gold","Silver","Gross labor hour","US dollar"]
x=np.arange(4)
rows=list(csv.DictReader((root/"selected-results.csv").open()))
fig,ax=plt.subplots(figsize=(8,4.0))
for i,(basket,col) in enumerate([("food","#198574"),("energy","#365A93")]):
    vals=[float(r["change_pct"]) for r in rows if r["basket"]==basket]
    marks=ax.bar(x+(i-.5)*.36,vals,.36,label=basket.title(),color=col)
    ax.bar_label(marks,labels=[f"{v:+.1f}%" for v in vals],fontsize=8,padding=3)
ax.axhline(0,color="#333",lw=.8);ax.set_xticks(x,labels);ax.set_ylabel("Change (%)");ax.set_ylim(-90,180);ax.legend(frameon=False,loc="upper right")
fig.tight_layout();fig.savefig(root/"figures/basket-change.png",dpi=180);plt.close(fig)
fig,ax=plt.subplots(figsize=(8,4.0))
den=np.array([16,16,16,6]);x=np.arange(4)
for i,(label,n,col) in enumerate([("Gold",[16,5,15,5],colors[0]),("Silver",[16,1,3,3],colors[1]),("Nominal USD",[0,0,0,0],colors[3])]):
    marks=ax.bar(x+(i-1)*.23,100*np.array(n)/den,.23,label=label,color=col)
    ax.bar_label(marks,labels=[f"{a}/{b}" for a,b in zip(n,den)],padding=3,fontsize=8)
ax.set_xticks(x,["HRW wheat","Brent crude","US natural gas","Australian coal"]);ax.set_ylim(0,114);ax.set_ylabel("Positive observed windows (%)");ax.legend(frameon=False,loc="upper center",bbox_to_anchor=(.5,-.13),ncol=3)
fig.tight_layout();fig.savefig(root/"figures/benchmark-windows.png",dpi=180);plt.close(fig)
