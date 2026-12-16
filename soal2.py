"""Penugasan minimum, nomor kelas eksternal 1..4."""
from itertools import combinations, permutations
from math import inf
from heapq import heappush, heappop

C = [[5,9,13,9],[12,2,14,12],[10,12,8,5],[12,3,12,13]]


def reduce_matrix(M):
    A = [row[:] for row in M]
    shifts = []
    for axis in range(2):
        minima = [min(row) if min(row) != inf else 0 for row in A]
        shifts.append(minima)
        reduced = [[x-b for x in row] for row,b in zip(A,minima)]
        A = [list(row) for row in zip(*reduced)]
    return A, shifts


def cost(path, matrix=C):
    return sum(matrix[i][j-1] for i,j in enumerate(path))


def bnb(matrix=C):
    n = len(matrix)
    nodes, agenda, events = {}, [], []
    def add(M, pid, path, edge):
        A, (r,c) = reduce_matrix(M)
        bound = (nodes[pid]['lb'] if pid else 0)+edge+sum(r)+sum(c)
        idx = len(nodes)+1
        nodes[idx] = dict(path=path,parent=pid,A=A,r=r,c=c,edge=edge,lb=bound)
        heappush(agenda,(bound,idx))
    add(matrix,0,(),0)
    while agenda:
        lb, i = heappop(agenda)
        path, A = nodes[i]['path'], nodes[i]['A']
        k = len(path)
        if k < n:
            for j in range(n):
                if j+1 in path:
                    continue
                M = [[inf if u==k or v==j else x for v,x in enumerate(row)]
                     for u,row in enumerate(A)]
                add(M,i,path+(j+1,),A[k][j])
        events.append((i,[idx for _,idx in sorted(agenda)]))
        if k == n:
            return nodes,events,path,lb


def dp(M=C):
    n = len(M)
    F, records = {():0}, []
    for size in range(1,n+1):
        k = n-size
        for S in combinations(range(1,n+1),size):
            parts = [(j,M[k][j-1],F[tuple(x for x in S if x!=j)]) for j in S]
            F[S] = min(a+b for j,a,b in parts)
            choices = [j for j,a,b in parts if a+b==F[S]]
            records.append((k+1,S,parts,F[S],choices))
    picks = {s:js[0] for k,s,p,v,js in records}
    S = tuple(range(1,n+1))
    val, path = F[S], []
    while S:
        path.append(picks[S])
        S = tuple(x for x in S if x!=path[-1])
    return records,tuple(path),val


def verify(M):
    N,E,path,val = bnb(M)
    rec,p2,v2 = dp(M)
    paths = list(permutations(range(1,len(M)+1)))
    best = min(cost(p,M) for p in paths)
    assert val == v2 == best == cost(path,M) == cost(p2,M)
    for node in N.values():
        pre = node['path']
        assert node['lb'] <= min(cost(p,M) for p in paths if p[:len(pre)]==pre)
    return [p for p in paths if cost(p,M)==best]


if __name__ == '__main__':
    from random import Random
    N,E,path,c = bnb()
    for i,node in N.items():
        print(i,node)
    print('Agenda',E,'hasil',path,c)
    for row in dp()[0]:
        print(row)
    print('Optimal',verify(C),'dari 24 permutasi')
    rng = Random(61)
    for _ in range(100):
        verify([[rng.randrange(16) for j in range(4)] for i in range(4)])
    print('PASS seluruh bound dan optimum, termasuk 100 matriks tambahan')
