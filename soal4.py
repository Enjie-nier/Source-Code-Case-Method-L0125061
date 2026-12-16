"""Instansi W79 S4_42. Semua nilai uang dalam 0,01 SPD."""
from fractions import Fraction
from heapq import heappush, heappop
from math import gcd
from itertools import combinations
from typing import NamedTuple


class Item(NamedTuple):
    sku: int
    cost: int
    profit: int
    a: int


# Hanya koefisien subsoal, dihitung dari lima SKU pertama.
items = [Item(1,27020,25960,51), Item(2,54618,28136,66),
         Item(3,86044,50534,63), Item(4,13428,9331,59),
         Item(5,8806,6119,59)]
B = sum(i.cost for i in items)//2


def totals(subset):
    return (sum(i.profit for i in subset),sum(i.cost for i in subset),
            sorted(i.sku for i in subset))


def greedy(I,b):
    order = sorted(I,key=lambda i:(-Fraction(100-i.a,i.a),-i.profit,i.sku))
    picks = []
    for item in order:
        if item.cost <= b:
            picks.append(item)
            b -= item.cost
    return totals(picks),len(order)


def dense(I,b):
    # Versi skalar dari DP 1D tim. Biaya dan profit positif.
    I = sorted(I)
    g = gcd(*(i.cost for i in I))
    cap = min(b,sum(i.cost for i in I))//g
    F, masks = [0]*(cap+1), [0]*(cap+1)
    steps = writes = 0
    for k,i in enumerate(I):
        w = i.cost//g
        for x in range(cap,w-1,-1):
            steps += 1
            cand = F[x-w]+i.profit
            if cand > F[x]:
                F[x] = cand
                masks[x] = masks[x-w] | (1<<k)
                writes += 1
    x = F.index(max(F))
    result = totals([i for k,i in enumerate(I) if masks[x] & (1<<k)])
    assert result[0] == F[x]
    return result,(g,cap,steps,writes)


def brute(I,b):
    feasible = []
    for n in range(len(I)+1):
        for subset in combinations(I,n):
            p,c,s = totals(subset)
            if c<=b:
                feasible.append((p,c,s))
    return min(feasible,key=lambda t:(-t[0],t[1],t[2]))


def bnb(I,b):
    order = sorted(I,key=lambda i:(-Fraction(i.profit,i.cost),i.sku))
    nodes, agenda, log = [], [], []
    best = (0,0,[])

    def add(path,c,p,parent):
        left, ub = b-c, Fraction(p)
        terms = [str(p)]
        if left >= 0:
            for i in order[len(path):]:
                if not left:
                    break
                take = min(left,i.cost)
                ub += Fraction(take*i.profit,i.cost)
                terms.append(str(i.profit) if take==i.cost else
                             f'{take}×{i.profit}/{i.cost}')
                left -= take
        idx = len(nodes)+1
        limit = int(ub) if c<=b else None
        node = dict(id=idx,parent=parent,path=path,c=c,p=p,ub=limit,
                    formula=' + '.join(terms) if c<=b else '—',
                    before=best[0],status='biaya' if c>b else 'hidup')
        nodes.append(node)
        if limit is not None:
            if limit<=best[0]:
                node['status']='batas'
            else:
                heappush(agenda,(-limit,idx))

    add('',0,0,0)
    while agenda:
        neg,idx = heappop(agenda)
        node = nodes[idx-1]
        path,c,p = node['path'],node['c'],node['p']
        node['before'] = best[0]
        if -neg <= best[0]:
            node['status']='batas'
        else:
            if p>best[0]:
                best = totals([i for i,x in zip(order,path) if x=='1'])
            if len(path)==len(order):
                node['status']='daun'
            elif -neg<=best[0]:
                node['status']='tutup'
            else:
                node['status']='ekspansi'
                item = order[len(path)]
                add(path+'1',c+item.cost,p+item.profit,idx)
                add(path+'0',c,p,idx)
        log.append((idx,best[0],[j for _,j in sorted(agenda)]))
    return best,order,nodes,log


def verify(I,b):
    best,order,nodes,log = bnb(I,b)
    assert best[0] == brute(I,b)[0] == dense(I,b)[0][0]
    for node in nodes:
        if node['ub'] is not None:
            rest = order[len(node['path']):]
            assert node['p']+brute(rest,b-node['c'])[0] <= node['ub']


if __name__ == '__main__':
    from random import Random
    best,order,nodes,log = bnb(items,B)
    print('Modal',B,'urutan',[i.sku for i in order])
    print('Greedy',greedy(items,B))
    print('DP',dense(items,B))
    print('B&B',best,'brute force',brute(items,B))
    for node in nodes:
        print(node)
    print('Agenda',log)
    verify(items,B)
    rng = Random(61)
    for _ in range(150):
        pool = [Item(i,rng.randint(1,25),rng.randint(1,40),50)
                for i in range(1,rng.randint(2,8))]
        verify(pool,rng.randrange(90))
    print('PASS optimum dan batas atas, termasuk 150 instansi tambahan')
