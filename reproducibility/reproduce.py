"""Reproduce measurement sensitivity and programme figures from frozen CSV inputs.
Run from any directory: python reproduce.py. Dependencies: pandas, numpy, matplotlib.
No regression or causal estimates are fitted. All scenarios are measurement diagnostics.
"""
from pathlib import Path
import numpy as np,pandas as pd,json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parent;D=R/'data';O=R/'results';F=R.parent/'figs';O.mkdir(exist_ok=True);F.mkdir(exist_ok=True)
d=pd.read_csv(D/'11_National_Data.csv');d=d[~d.iso3.isin(['DZA','DJI','EGY','LBY','MAR','TUN'])].copy();a=d[d.wave==2025].set_index('iso3')
blocks=[['id_auth2'],['gt_i42','gt_i423','gt_i424'],['gt_i6','gt_i66','gt_i67'],['gt_i22','gt_i222','gt_i223','gt_i224'],['gt_i2','gt_i24','gt_i3','gt_i34','gt_i4','gt_i44'],['gt_i513','gt_i77','gt_i88','gt_i97','gt_i119','gt_i126','gt_i146']]
maxs=[1,3,3,1,2,3,2,2,2,4,1,2,2,2,2,2,2,2,2,2,2,2,2,2]
items=sum(blocks,[]);assert len(items)==len(maxs)
x=a[items].div(maxs,axis=1)
def scores(z,flat=False,drop=None):
 b=[ [c for c in g if c!=drop] for g in blocks]
 def avg(cols):return z[cols].mean(axis=1,skipna=False)
 if flat:return pd.DataFrame({'Identity':avg(b[0]+b[1]),'Payments':avg(b[2]+b[3]),'Exchange':avg(b[4]+b[5])})
 # When the sole authentication item is omitted, identity uses remaining PKI block.
 vals=[]
 for i,j in [(0,1),(2,3),(4,5)]:vals.append(avg(b[j]) if not b[i] else (avg(b[i])+avg(b[j]))/2)
 return pd.DataFrame(dict(zip(['Identity','Payments','Exchange'],vals)))
c=scores(x);base=c.mean(axis=1,skipna=False);assert np.nanmax(abs(base-a.dpi_found2))<1e-10
complete=base.dropna().index;assert len(complete)==47
results=[];detail=[]
def record(name,val,pop=complete,note=''):
 v=val.reindex(pop).dropna();r=val.get('RWA',np.nan) if 'RWA' in pop else np.nan;peers=v.drop('RWA',errors='ignore')
 results.append([name,len(v),r,v.median(),r-v.median(),peers.median(),r-peers.median(),note])
 for iso,q in v.items():detail.append([name,iso,q])
record('Original nested arithmetic mean',base)
record('Equal item weights within components',scores(x,flat=True).mean(axis=1,skipna=False))
record('Geometric mean of components',c.prod(axis=1,skipna=False)**(1/3),note='Zero-sensitive aggregation: any zero component implies zero.')
record('Minimum component',c.min(axis=1,skipna=False),note='Bottleneck summary, not a validated alternative index.')
# Architecture-neutral affirmative capability coding, not a measure of actual shared reuse.
y=x.copy()
neutral=['gt_i423','gt_i66','gt_i222','gt_i223']+blocks[5]
for k in neutral:y[k]=a[k].where(a[k].isna(),(a[k]>0).astype(float))
record('Architecture-neutral affirmative categories',scores(y).mean(axis=1,skipna=False),note='Any reported architecture/method gets 1; does not establish shared reuse.')
for k in items:
 record('Leave out '+k,scores(x,drop=k).mean(axis=1,skipna=False),note='Nested block weights renormalized; same 47-country sample.')
unknown=['gt_i423','gt_i66','gt_i222','gt_i223','gt_i24','gt_i34','gt_i44']
combined=['gt_i424','gt_i224','gt_i3']
u=x.copy()
for k in unknown:u.loc[a[k]==0,k]=np.nan
us=scores(u).mean(axis=1,skipna=False);common=us.dropna().index
record('Original on explicit-unknown complete cases',base,common,'Matched sample for explicit unknowns-as-missing.')
record('Explicit unknowns treated as missing',us,common,'Known no/unknown combined codes remain ambiguous.')
v=u.copy()
for k in combined:v.loc[a[k]==0,k]=np.nan
vs=scores(v).mean(axis=1,skipna=False);common2=vs.dropna().index
record('Original on conservative complete cases',base,common2,'Matched sample for all unknown or no/unknown categories.')
record('Unknown and No/Unknown treated as missing',vs,common2,'Selection diagnostic; no imputation or zero substitution.')
res=pd.DataFrame(results,columns=['scenario','n','rwanda','ssa_median','gap','median_excluding_rwanda','gap_excluding_rwanda','interpretation']);res.to_csv(O/'measurement_sensitivity.csv',index=False)
pd.DataFrame(detail,columns=['scenario','iso3','score']).to_csv(O/'measurement_country_scores.csv',index=False)
weights=[]
for g in blocks:
 for k in g:weights.append([k,1/6/len(g),maxs[items.index(k)],'Unknown' if k in unknown else 'No/Unknown inseparable' if k in combined else 'No or not operational'])
pd.DataFrame(weights,columns=['item','effective_weight_in_original_composite','normalization_divisor','zero_interpretation']).to_csv(O/'effective_weights.csv',index=False)
assert abs(sum(v[1] for v in weights)-1)<1e-12
pd.DataFrame([{'item':k,'zero_count_2025':int((a[k]==0).sum()),'missing_count_2025':int(a[k].isna().sum()),'zero_meaning':weights[i][3]} for i,k in enumerate(items)]).to_csv(O/'missingness.csv',index=False)
# audit remains transcription agreement, not construct validation
au=pd.read_csv(D/'25_GTMI_Audit.csv');assert len(au)==2970 and (au.thesis==au.official).all()
# Independent descriptive comparisons and original 15 weights
nat=[]
for k in ['dpi_core3','dpi_found2','dpi_id2','dpi_pay2','dpi_exch2']:
 q=a[k].dropna();nat.append([k,a.loc['RWA',k],len(q),q.median(),q.quantile(.25),q.quantile(.75)])
pd.DataFrame(nat,columns=['measure','rwanda','n','median','q25','q75']).to_csv(O/'national_statistics.csv',index=False)
ww=[]
for i in range(2,7):
 for j in range(2,7):
  k=10-i-j
  if 2<=k<=6:
   vals=c.loc[complete].dot(np.array([i,j,k])/10);ww.append([i/10,j/10,k/10,vals.RWA,vals.median(),vals.RWA-vals.median()])
pd.DataFrame(ww,columns=['identity_weight','payment_weight','exchange_weight','rwanda','median','gap']).to_csv(O/'component_weights.csv',index=False)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
pay=pd.read_csv(D/'eicv7_payments.csv');ph=pd.read_csv(D/'eicv7_phone_ownership.csv');full=pd.read_csv(D/'eicv7_full_payment.csv');order=['DS','cPW','ePW','NSDS'];colors=['#087E8B','#A4C9CE','#E5BB80','#A95726']
fig,ax=plt.subplots(2,2,figsize=(11,8.2));z=pay[pay.poverty=='Total'].set_index('component').loc[order];left=np.zeros(4)
for k,color,lab in zip(['on_time','delay_1_10','delay_11_20','delay_over20'],colors,['On time','1–10 days','11–20 days','>20 days']):
 ax[0,0].barh(order,z[k],left=left,color=color,label=lab)
 for i,vv in enumerate(z[k]):ax[0,0].text(left[i]+vv/2,i,f'{vv:.1f}',ha='center',va='center',fontsize=8)
 left+=z[k].to_numpy()
ax[0,0].invert_yaxis();ax[0,0].set(xlim=(0,100.2),xlabel='Beneficiaries receiving latest payment (%)',title='A  Payment timing');ax[0,0].legend(ncol=2,fontsize=8,loc='upper center',bbox_to_anchor=(.5,-.18),frameon=False)
z=ph.set_index('component').loc[order];ax[0,1].errorbar(z.estimate,range(4),xerr=[z.estimate-z.ci_low,z.ci_high-z.estimate],fmt='o',color=colors[0],capsize=3);ax[0,1].set(yticks=range(4),yticklabels=order,xlim=(0,100),xlabel='Beneficiary households owning a phone (%)',title='B  Phone ownership (95% CI)');ax[0,1].invert_yaxis()
for i,(p,color,m) in enumerate([('Extremely poor',colors[3],'o'),('Moderately poor',colors[0],'^'),('Non-poor','#233B50','s')]):
 z=pay[pay.poverty==p].set_index('component').loc[order];ax[1,0].plot(range(4),z.delay_over20,marker=m,color=color,label=p)
 z=full[full.poverty==p].set_index('component').loc[['cPW','ePW']];ax[1,1].bar(np.arange(2)+(i-1)*.23,z.full_payment,width=.23,color=color,label=p)
ax[1,0].set(xticks=range(4),xticklabels=order,ylim=(0,100),ylabel='Latest-payment recipients (%)',title='C  Delays exceeding 20 days');ax[1,0].legend(fontsize=8,frameon=False)
ax[1,1].set(xticks=range(2),xticklabels=['cPW','ePW'],ylim=(0,100),ylabel='Public-works beneficiaries (%)',title='D  Full payment for work in prior 12 months');ax[1,1].legend(fontsize=8,frameon=False)
fig.tight_layout(h_pad=3);fig.savefig(F/'Figure_Programme_Delivery.pdf',bbox_inches='tight');plt.close(fig)
# National profile uses original recorded-category coding, retained only as sensitivity context.
fig,ax=plt.subplots(1,2,figsize=(10,4));z=pd.DataFrame(nat,columns=['k','r','n','med','q1','q3']).set_index('k');ks=['dpi_found2','dpi_id2','dpi_pay2','dpi_exch2']
for j,k in enumerate(ks):
 row=z.loc[k];ax[0].plot([row.q1,row.q3],[j,j],lw=7,color='#B8C6CF');ax[0].scatter(row.med,j,marker='D',color='#233B50');ax[0].scatter(row.r,j,color='#087E8B')
ax[0].set(yticks=range(4),yticklabels=['Composite','Identity','Payments','Exchange'],xlim=(0,1),xlabel='Original recorded-category summary',title='A  Rwanda (circle), SSA median (diamond)');ax[0].invert_yaxis()
rw=d[d.iso3=='RWA'].set_index('wave')
for k,label,color in [('dpi_id2','Identity','#233B50'),('dpi_pay2','Payments','#A95726'),('dpi_exch2','Exchange','#087E8B')]:ax[1].plot([2022,2025],rw.loc[[2022,2025],k],marker='o',label=label,color=color)
ax[1].set(xticks=[2022,2025],ylim=(0,1),title='B  Recorded components across waves');ax[1].legend(fontsize=9)
fig.tight_layout();fig.savefig(F/'Figure_R1_National_Profile.pdf',bbox_inches='tight');plt.close(fig)
print(res.to_string(index=False));print('Audit: 2970 matched; original composite reconstructed.')
