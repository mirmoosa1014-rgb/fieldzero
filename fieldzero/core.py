"""Explicit synthetic sensor, local polynomial calibration and paired evaluation."""
import math,random
from statistics import mean
FAMILIES=('nominal','hot','aging','reversed')
POLICIES=('raw','offset','learned')
def scenario(seed,family='nominal',calibration=False):
    if type(seed)!=int or not 0<=seed<=100000:raise ValueError('seed must be an integer from 0 to 100000')
    if family not in FAMILIES:raise ValueError('unknown family')
    rng=random.Random(seed);phase=rng.uniform(0,2*math.pi);rows=[]
    for i in range(240):
        hour=i/4
        temperature=20+10*math.sin(i/37+phase)+(12 if family=='hot' else 0)
        truth=30+12*math.sin(i/23+phase)+3*math.sin(i/7)
        x=temperature-20
        bias=2+.4*x+.02*x*x
        if family=='aging':bias+=i*.035
        if family=='reversed':bias=2-.4*x-.02*x*x
        observed=truth+bias+rng.gauss(0,.8)
        reference=truth+rng.gauss(0,.15)
        rows.append(dict(hour=hour,temperature=temperature,observed=observed,truth=truth,reference=reference if calibration else None))
    return rows

def solve(a,b):
    a=[list(row)+[value] for row,value in zip(a,b)];n=len(b)
    for col in range(n):
        pivot=max(range(col,n),key=lambda r:abs(a[r][col]));a[col],a[pivot]=a[pivot],a[col]
        if abs(a[col][col])<1e-12:raise ValueError('singular calibration')
        divisor=a[col][col];a[col]=[v/divisor for v in a[col]]
        for r in range(n):
            if r!=col:
                factor=a[r][col];a[r]=[v-factor*w for v,w in zip(a[r],a[col])]
    return [row[-1] for row in a]

def features(temperature,degree):return [( (temperature-20)/10)**i for i in range(degree+1)]
def fit(seeds,degree=2,ridge=0.):
    seeds=list(seeds)
    if degree not in (1,2) or not math.isfinite(ridge) or ridge<0:raise ValueError('invalid model configuration')
    rows=[r for seed in seeds for r in scenario(seed,calibration=True)]
    if not rows:raise ValueError('training seeds required')
    x=[features(r['temperature'],degree) for r in rows];y=[r['observed']-r['reference'] for r in rows];n=degree+1
    a=[[sum(v[i]*v[j] for v in x)+(ridge if i==j and i>0 else 0) for j in range(n)] for i in range(n)]
    b=[sum(v[i]*target for v,target in zip(x,y)) for i in range(n)]
    return dict(schema=1,degree=degree,ridge=ridge,coefficients=solve(a,b),offset=mean(y),train_seeds=seeds,training_rows=len(rows),temperature_range=[min(r['temperature'] for r in rows),max(r['temperature'] for r in rows)])

def validate_model(model):
    if not isinstance(model,dict) or type(model.get('schema')) is not int or model['schema']!=1:
        raise ValueError('unsupported calibration schema')
    degree=model.get('degree');coefficients=model.get('coefficients')
    if type(degree) is not int or degree not in (1,2):raise ValueError('invalid calibration degree')
    if not isinstance(coefficients,(list,tuple)) or len(coefficients)!=degree+1:
        raise ValueError('calibration coefficient count must match degree')
    values=[*coefficients,model.get('offset')]
    if not all(isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v) for v in values):
        raise ValueError('calibration coefficients and offset must be finite numbers')
    return model

def corrected(observed,temperature,model,policy):
    # Deliberately accepts no truth, reference, family, seed, or future observations.
    if policy not in POLICIES:raise ValueError('unknown policy')
    if not all(isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v) for v in (observed,temperature)):raise ValueError('finite measurements required')
    if policy!='raw':validate_model(model)
    correction=0 if policy=='raw' else model['offset'] if policy=='offset' else sum(c*x for c,x in zip(model['coefficients'],features(temperature,model['degree'])))
    return observed-correction

def evaluate(rows,model,policy):
    predicted=[corrected(r['observed'],r['temperature'],model,policy) for r in rows]
    errors=[p-r['truth'] for p,r in zip(predicted,rows)]
    return dict(rmse=math.sqrt(mean(e*e for e in errors)),mae=mean(abs(e) for e in errors),bias=mean(errors),false_positive=sum(p>=40 and r['truth']<40 for p,r in zip(predicted,rows)),false_negative=sum(p<40 and r['truth']>=40 for p,r in zip(predicted,rows)),samples=len(rows),prediction=predicted)
