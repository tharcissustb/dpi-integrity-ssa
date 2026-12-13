from pathlib import Path
import textwrap
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch,FancyArrowPatch
R=Path(__file__).resolve().parent.parent
plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42})
fig,ax=plt.subplots(figsize=(12,8.2));ax.set(xlim=(0,12),ylim=(0,8.2));ax.axis('off')
navy='#20394D';teal='#087E8B';pale='#EDF4F6';orange='#A65A2E'
def box(x,y,w,h,t,fc=pale,ec=navy,size=10):
 ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.04,rounding_size=.06',fc=fc,ec=ec,lw=.9))
 wrapped='\n'.join(textwrap.fill(line,width=max(20,int(w*11))) for line in t.split('\n'))
 ax.text(x+w/2,y+h/2,wrapped,ha='center',va='center',fontsize=size,color=navy,linespacing=1.08)
def arrow(a,b,dashed=False,color=navy):ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-|>',mutation_scale=10,lw=1.1,color=color,linestyle='--' if dashed else '-'))
box(.2,7.25,11.6,.7,'COMPARISON CONFIGURATIONS: C0 manual; C1 standalone; C2 bilateral links; C3 reusable governed functions\nP1 compares C3 with task-matched C2; configurations are alternatives, not maturity stages',size=10)
box(.2,6.25,11.6,.65,'INFRASTRUCTURE LEVEL  |  Identity and trust • Payments • Governed data exchange\nExposure: functions actually reused, service coverage and dependency scope',fc='#DBEEF0',size=11)
arrow((6,6.25),(6,5.94))
box(.2,5.25,11.6,.65,'ORGANIZATIONAL LEVEL  |  Administrative applications and decision stages\nRegistration/eligibility • Authorization • Settlement/receipt • Investigation/appeal',size=11)
centers=[1.25,3.62,6,8.38,10.75]
texts=[('Identity assurance\nP1, P4','Valid records; eligibility\nseparate from authentication'),('Payment traceability\nP2','Linkable amounts and receipt;\nindependent reconciliation;\ncorrective authority'),('Cross-agency verification\nP1, P6','Provenance; matching;\nauthorized API access'),('Procedural standardization\nP1, P5','Protected logs; reviewable\noverrides; accountable discretion'),('Actionable oversight\nP3, P4','Prior capacity; independence;\nmandate; accessible appeal')]
for x,(mech,cond) in zip(centers,texts):
 arrow((x,5.25),(x,4.94));box(x-1.05,3.65,2.1,1.25,mech+'\n\n'+cond,size=9)
 arrow((x,3.65),(x,3.32))
box(.2,2.65,11.6,.65,'TRANSACTION / USER LEVEL  |  Intermediate signals: mismatches, failed checks, alerts and complaints\nMeasure detection, investigation, justified disposition and remedy separately (P2–P4)',size=10)
for x in [2.1,6,9.9]:arrow((x,2.65),(x,2.33))
box(.2,1.55,3.8,.75,'SUBSTANTIATED MISCONDUCT\nUnauthorized payments / unofficial demands',fc='#DBEEF0',size=10)
box(4.1,1.55,3.8,.75,'SERVICE RELIABILITY\nDelay, completion, entitlement–receipt gap',fc='#DBEEF0',size=10)
box(8,1.55,3.8,.75,'LEGITIMATE ACCESS\nValid claims blocked; duration and user cost',fc='#DBEEF0',size=10)
box(.2,.2,7.5,.85,'ADVERSE PATHS  |  Cross-service exclusion (P4); displacement (P5);\nshared-record fault reach (P6).\nP6 conditions: dependency scope, isolation, provenance and correction latency.',fc='#FFF1E4',ec=orange,size=9.5)
box(8,.2,3.8,.85,'CORRECTION FEEDBACK (P4, P6)\nVerified remedy → source correction\n→ dependent services notified',size=9.5)
arrow((9.9,1.55),(9.9,1.08),True,teal)
# Feedback to application via outer edge, not sequential mechanism chain.
ax.plot([11.87,11.97,11.97],[.63,.63,6.58],ls='--',color=teal,lw=1)
arrow((11.97,6.58),(11.8,6.58),True,teal)
for target in [2.1,6,9.9]:arrow((4,1.08),(target,1.51),True,orange)
fig.savefig(R/'figs/Figure_Framework.pdf',bbox_inches='tight');fig.savefig(R/'figs/Figure_Framework.png',dpi=300,bbox_inches='tight');plt.close(fig)
