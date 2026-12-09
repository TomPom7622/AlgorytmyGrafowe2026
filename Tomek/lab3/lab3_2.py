import heapq 
from dimacs import *

class Node:
    def __init__(self,ind):
        self.edges = {}
        self.combined = {ind}
        self.active = True
        self.ind = ind

    def addEdge( self, to, weight):
        self.edges[to] = self.edges.get(to,0) + weight

    def delEdge( self, to ):
        del self.edges[to]                              # usuń krawędź do zadanego wierzchołka

def merge_vertices(G, x, y):
    if x.ind < y.ind:
        tmp=y
        y=x
        x=tmp

    y.delEdge(x.ind)
    for v,w in list(x.edges.items()):
        if v == y.ind:
            continue
        G[v].delEdge(x.ind)
        G[v].addEdge(y.ind,w)
        y.addEdge(v,w)
    x.edges.clear()
    x.active = False
    y.combined = y.combined | x.combined

def minimum_cut_phase(G):
    n = len(G)
    st = [0]
    ver_sum = [G[v].edges.get(0,0) for v in range(n)]
    visited = [False for _ in range(n)]
    visited[0] = True
    last_value = 0
    pq = [(-G[v].edges.get(0,0),v) for v in range(n)]
    heapq.heapify(pq)
    while len(pq)>0:
        w,v = heapq.heappop(pq)
        if not visited[v] and G[v].active:
            last_value = -w
            visited[v] = True
            st.append(v)
            for u,w in G[v].edges.items():
                if not visited[u] and G[u].active:
                    ver_sum[u] += w
                    heapq.heappush(pq, (-ver_sum[u], u))

    s = st[-1]
    t = st[-2]

    merge_vertices(G,G[s],G[t])
    return last_value

def minimum_cut(G):
    res = float("inf")
    n=len(G)
    for _ in range(n-1):
        res = min(res,minimum_cut_phase(G))
    return res


(V, L) = loadWeightedGraph("cycle")
if V >= 1:
    G = [ Node(i) for i in range(V) ]
    for (x,y,c) in L:                        # przeglądaj krawędzie z listy
        print( "krawedz miedzy", x, "i", y,"o wadze", c )   # wypisuj
    for (x,y,c) in L:
        if x != y:
            G[x-1].addEdge(y-1,c)
            G[y-1].addEdge(x-1,c)
    print(minimum_cut(G))
else:
    print(0)