from pathlib import Path
import numpy as np,json,csv,hashlib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
O=Path(__file__).resolve().parent; F=O.parent/'fig';F.mkdir(exist_ok=True)
# Synthetic experiment only; no national calibration or full monetary model.
N=10000;T=12;SEED=20261112
rng=np.random.Generator(np.random.PCG64(SEED))
u=rng.uniform(size=N);cap=rng.uniform(8,16,size=(N,T))
schedules={'Quarterly':np.array([30 if t%3==0 else 0 for t in range(T)]),'Monthly equal':np.full(T,10.),'Monthly declining':120*np.arange(12,0,-1)/78}
assert all(np.isclose(x.sum(),120) for x in schedules.values())
results=[];records=[];outcomes={}
for regime in ['Fixed response','Changed response']:
 theta=(.7+.6*u) if regime=='Fixed response' else (.3+.6*u)
 for name,pay in schedules.items():
  backlog=np.zeros(N);served=np.zeros(N);peak=np.zeros(N)
  for t in range(T):
   due=backlog+theta*pay[t];done=np.minimum(due,cap[:,t]);backlog=due-done;served+=done;peak=np.maximum(peak,backlog)
  assert np.allclose(served+backlog,theta*120)
  outcomes[(regime,name)]=served
  q=np.quantile(served,[.05,.5,.95],method='linear')
  results.append(dict(regime=regime,schedule=name,mean=float(served.mean()),p05=float(q[0]),median=float(q[1]),p95=float(q[2]),mean_backlog=float(backlog.mean()),mean_peak=float(peak.mean())))
  for n in range(N):records.append([n,regime,name,theta[n],served[n],backlog[n],peak[n]])
paired=[]
for regime in ['Fixed response','Changed response']:
 for name in ['Monthly equal','Monthly declining']:
  d=outcomes[(regime,name)]-outcomes[(regime,'Quarterly')]
  paired.append(dict(regime=regime,contrast=name+' minus Quarterly',mean=float(d.mean()),mcse=float(d.std(ddof=1)/np.sqrt(N))))
with (O/'synthetic_inputs.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['run','uniform_response_draw']+[f'capacity_{t+1}' for t in range(T)]);w.writerows([[i,u[i],*cap[i]] for i in range(N)])
with (O/'synthetic_run_results.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['run','regime','schedule','theta','completed','closing_backlog','peak_backlog']);w.writerows(records)
config={'status':'SYNTHETIC illustrative queue; not full FQSEM','N':N,'T':T,'seed':SEED,'generator':'PCG64','numpy':np.__version__,'capacity':'iid U(8,16), independent of response draw','theta_fixed':'U(.7,1.3), fixed within run','theta_changed':'U(.3,.9), same underlying uniform draw','schedules':{k:v.tolist() for k,v in schedules.items()},'quantile_method':'linear','attempted_combinations':60000,'completed_combinations':60000,'failed_combinations':0,'accounting_check':'completed+backlog=120*theta; checked all paths','observed_data_used_for_calibration':False}
(O/'config.json').write_text(json.dumps(config,indent=2));(O/'results.json').write_text(json.dumps({'summaries':results,'paired':paired},indent=2))
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':14,'axes.spines.top':False,'axes.spines.right':False})
f,ax=plt.subplots(figsize=(10,4.8))
for (name,p),style in zip(schedules.items(),['-o','--s',':^']):ax.plot(np.arange(1,13),p,style,label=name,linewidth=2)
ax.set(xlabel='Month',ylabel='Financing tranche (synthetic units)',ylim=(0,34),xticks=np.arange(1,13));ax.legend(frameon=False);ax.grid(alpha=.15);f.tight_layout();f.savefig(F/'cap13_fig1.png',dpi=300);plt.close(f)
f,ax=plt.subplots(figsize=(10,4.6));labels=[]
for i,r in enumerate(results):
 ax.plot([r['p05'],r['p95']],[i,i],color='#546e7a',lw=2);ax.plot(r['median'],i,'o',color='black');labels.append(r['regime']+'\n'+r['schedule'])
ax.set_yticks(range(6),labels);ax.invert_yaxis();ax.set_xlabel('Completed service units: median and central 90% simulation range');ax.grid(axis='x',alpha=.15);f.subplots_adjust(left=.31,bottom=.17,right=.96,top=.96);f.savefig(F/'cap13_fig2.png',dpi=300);plt.close(f)
print(json.dumps({'summaries':results,'paired':paired},indent=2))
