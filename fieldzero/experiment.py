import argparse,json,csv
from pathlib import Path
from statistics import mean
from .core import scenario,fit,evaluate,FAMILIES,POLICIES

def save(path,data):path.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
def run(output,quick=False):
    output.mkdir(parents=True,exist_ok=True);train=list(range(100,112));validation=list(range(200,204 if quick else 208));test=list(range(300,302 if quick else 320));candidates=[]
    for degree in (1,2):
        for ridge in (0.,1.,100.):
            model=fit(train,degree,ridge);loss=mean(evaluate(scenario(s),model,'learned')['rmse'] for s in validation)
            candidates.append(dict(degree=degree,ridge=ridge,validation_rmse=loss))
    selected=min(candidates,key=lambda x:x['validation_rmse']);model=fit(train,selected['degree'],selected['ridge']);metrics=[];replays={}
    for family in FAMILIES:
        for seed in test:
            rows=scenario(seed,family);results={p:evaluate(rows,model,p) for p in POLICIES}
            for p,r in results.items():metrics.append(dict(family=family,seed=seed,policy=p,**{k:v for k,v in r.items() if k!='prediction'}))
            if seed==test[0]:replays[family]=dict(seed=seed,rows=rows,results=results)
    summary={f:{p:{k:mean(r[k] for r in metrics if r['family']==f and r['policy']==p) for k in ('rmse','mae','bias','false_positive','false_negative')} for p in POLICIES} for f in FAMILIES}
    report=dict(synthetic=True,units='illustrative ppm',threshold=40,train_seeds=train,validation_seeds=validation,test_seeds=test,candidates=candidates,selected=selected,summary=summary,metrics=metrics)
    save(output/'model.json',model);save(output/'benchmark.json',report);save(output/'replays.json',replays)
    with (output/'metrics.csv').open('w',newline='') as file:
        writer=csv.DictWriter(file,fieldnames=list(metrics[0]),lineterminator='\n');writer.writeheader();writer.writerows(metrics)
    print(json.dumps(summary,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--quick',action='store_true');p.add_argument('--output',type=Path);a=p.parse_args();run(a.output or Path('results/quick' if a.quick else 'results'),a.quick)
