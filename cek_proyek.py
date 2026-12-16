"""Uji opsional terhadap arsip tim. Argumen: direktori 01_Program_Demonstrasi."""
import sys, csv, hashlib
from pathlib import Path
from decimal import Decimal as D, ROUND_HALF_UP
import numpy as np
from soal4 import items, B, dense, greedy

root = Path(sys.argv[1]).resolve()
sys.path.insert(0,str(root))
from src.solver import solve
data = root/'data/derived/optimization_dataset.csv'
print('SHA256 CSV (LF)',hashlib.sha256(data.read_bytes().replace(b'\r\n',b'\n')).hexdigest())
with data.open(encoding='utf-8-sig') as f:
    pool = [(n,r) for n,r in enumerate(csv.DictReader(f),2)
            if (r['week_index'],r['method'],r['scenario_id'])==('79','ma4','S4_42')]
pool.sort(key=lambda pair:int(pair[1]['sku']))
assert len(pool)==44
with (root/'data/data_processed.csv').open(encoding='utf-8-sig') as f:
    hist = list(csv.DictReader(f))
rates = np.random.Generator(np.random.PCG64(42)).integers(50,71,size=44)
instance = dict(instance_id='W79_S4_42_sku1-5_rel50',budget_integer=B,items=[])
for (n,r),i,a in zip(pool,items,rates):
    past = sorted([x for x in hist if x['sku']==r['sku'] and x['week']<r['decision_week']],
                  key=lambda x:x['week'])
    assert len(past)==78
    def mean(key,scale):
        z = sum(D(x[key])*scale for x in past[-4:])/4
        return int(z.quantize(D('1'),rounding=ROUND_HALF_UP))
    q,p,a = mean('weekly_sales',1),mean('price',100),int(a)
    rev = q*p
    cost = (rev*a+50)//100
    assert (int(r['sku']),cost,rev-cost,a)==i
    cols = 'demand_estimate selling_price_integer procurement_cost_percent revenue_integer cost_integer profit_integer'
    assert [int(r[k]) for k in cols.split()]==[q,p,a,rev,cost,rev-cost]
    print(n,i.sku,[(x['weekly_sales'],x['price']) for x in past[-4:]],q,p,a,rev,cost,rev-cost)
    instance['items'].append(dict(sku=i.sku,cost_integer=cost,profit_integer=rev-cost,
                                  ratio_numerator=100-a,ratio_denominator=a))
for key,func in [('greedy',greedy),('dp_dense',dense)]:
    result,_ = solve(instance,key)
    print(key,result)
    assert func(items,B)[0]==(result['profit_integer'],result['cost_integer'],result['selected_skus'])
print('PASS data MA4, skenario, Greedy dan Dense DP tim')
