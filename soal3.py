"""Tree search per jalur, FIFO saat seri. Jarak pembanding dengan Floyd-Warshall."""
from heapq import heappop, heappush
from itertools import count
from math import inf

H = dict(zip('SABCDET',[12,10,15,8,14,5,0]))


def graph(d):
    G = {u:{} for u in H}
    for (u,v),w in zip(['SA','SB','AC','AD','BD','CE','CT','DE','ET','BT'],
                       [5,9,3,11,10,4,11,11,6,2*d+4]):
        G[u][v] = G[v][u] = w
    return G


def search(G, h=None, start='S'):
    order, agenda, steps = count(), [], []
    def push(path,g):
        f = g + (h[path[-1]] if h else 0)
        heappush(agenda,(f,next(order),path,g))
    push(start,0)
    while agenda:
        f,_,path,g = heappop(agenda)
        u = path[-1]
        if u != 'T':
            for v in sorted(G[u]):
                if v not in path:
                    push(path+v,g+G[u][v])
        steps.append(((path,g,f),[(p,c,a) for a,t,p,c in sorted(agenda)]))
        if u == 'T':
            return steps


def distances(G):
    D = {u:{v:0 if v==u else G[u].get(v,inf) for v in G} for u in G}
    for k in G:
        for u in G:
            for v in G:
                D[u][v] = min(D[u][v],D[u][k]+D[k][v])
    return {u:D[u]['T'] for u in G}


if __name__ == '__main__':
    G = graph(7)
    for h in [None,H]:
        steps = search(G,h)
        print('A*' if h else 'UCS','ekspansi',len(steps)-1)
        for row in steps:
            print(row)
        assert steps[-1][0][1] == distances(G)['S']
    universal = min(distances(graph(d))['B'] for d in range(10))
    for d in range(10):
        g = graph(d)
        dist = distances(g)
        print(d,dist)
        for u in H:
            assert search(g,start=u)[-1][0][1] == dist[u]
        assert universal <= dist['B']
        assert search(g,dict(H,B=universal))[-1][0][1] == dist['S']
    print('PASS h(B)',universal,'varian 7 ekspansi revisi',len(search(G,dict(H,B=universal)))-1)
