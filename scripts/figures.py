import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1];b=json.loads((root/'results/benchmark.json').read_text());r=json.loads((root/'results/replays.json').read_text())
plt.rcParams.update({'figure.facecolor':'#070B16','axes.facecolor':'#0E1728','text.color':'#E7F0FA','axes.labelcolor':'#8AA0B8','xtick.color':'#8AA0B8','ytick.color':'#8AA0B8','axes.edgecolor':'#17304A','font.size':10,'svg.hashsalt':'fieldzero'})
colors={'raw':'#FFB020','offset':'#7AA2FF','learned':'#3EE0FF'};fig,axes=plt.subplots(2,2,figsize=(13,9),layout='constrained');families=list(b['summary'])
for j,(p,c) in enumerate(colors.items()):
 axes[0,0].bar([i+(j-1)*.25 for i in range(4)],[b['summary'][f][p]['rmse'] for f in families],.25,color=c,label=p)
axes[0,0].set(xticks=range(4),xticklabels=families,ylabel='Mean per-run RMSE (illustrative ppm)',title='A · Calibration helps until the response changes');axes[0,0].legend(facecolor='#0E1728',labelcolor='#E7F0FA')
for f,marker in zip(families,['o','s','^','x']):
 rows=[x for x in b['metrics'] if x['family']==f and x['policy']=='learned'];axes[0,1].scatter([x['false_positive'] for x in rows],[x['false_negative'] for x in rows],label=f,marker=marker)
axes[0,1].set(xlabel='False threshold events / 240 samples',ylabel='Missed threshold events / 240 samples',title='B · Learned correction: downstream mistakes');axes[0,1].legend(facecolor='#0E1728',labelcolor='#E7F0FA')
replay=r['reversed'];hours=[x['hour'] for x in replay['rows']]
for p,c in colors.items():axes[1,0].plot(hours,[v-row['truth'] for v,row in zip(replay['results'][p]['prediction'],replay['rows'])],color=c,lw=1,label=p)
axes[1,0].axhline(0,color='#8AA0B8',ls='--');axes[1,0].set(xlabel='Time (hours)',ylabel='Error (illustrative ppm)',title='C · Reversed-response failure, seed 300')
for i,f in enumerate(families):
 diffs=[]
 for seed in b['test_seeds']:
  pair={x['policy']:x['rmse'] for x in b['metrics'] if x['family']==f and x['seed']==seed};diffs.append(pair['learned']-pair['offset'])
 axes[1,1].scatter([i+(j%5-2)*.03 for j in range(len(diffs))],diffs,color='#3EE0FF',s=20)
axes[1,1].axhline(0,color='#8AA0B8',ls='--');axes[1,1].set(xticks=range(4),xticklabels=families,ylabel='Learned minus offset RMSE (ppm)',title='D · Every paired test run; negative is better')
fig.suptitle('FIELDZERO / 80 held-out synthetic runs · 3 correction methods\nNo physical sensor or real air-quality measurements',fontsize=17)
for ax in axes.flat:ax.grid(color='#17304A',alpha=.6);ax.set_axisbelow(True)
for ext in ['png','svg']:fig.savefig(root/f'docs/images/evaluation.{ext}',dpi=160,metadata={'Date':None} if ext=='svg' else None)
p=root/'docs/images/evaluation.svg';p.write_text('\n'.join(x.rstrip() for x in p.read_text().splitlines())+'\n')
