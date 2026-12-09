from collections import deque
from dimacs import *
def bfs(G,s,t,parent):
    n=len(G)
    vis = [False for _ in range(n)]
    q = deque()

    q.append(s)
    vis[s] = True

    parent[s] = None

    while q:
        u = q.popleft()

        for v in range(n):
            if not vis[v] and G[u][v] > 0:
                vis[v] = True
                parent[v] = u
                if v == t:
                    return True
                q.append(v)
    return False

def ford_fulkerson(G, source, sink):
    n = len(G)

    rG = [ [ G[i][j] for j in range(n)] for i in range(n) ]
    parent = [ None for _ in range(n)]
    max_flow = 0

    while bfs(rG, source, sink, parent):
        path_flow = float("inf")
        v = sink
        
        while v != source:
            u = parent[v]
            path_flow = min(path_flow, rG[u][v])
            v = u

        v = sink
        while v != source:
            u = parent[v]
            rG[u][v] -= path_flow
            rG[v][u] += path_flow
            v = u

        max_flow += path_flow

    return max_flow

def main():
    (V, L) = loadWeightedGraph("clique200")
    if V == 1:
        return 0
    G=[ [ 0 for _ in range(V) ] for _ in range(V)]
    for v,u,w in L:
        G[v-1][u-1] += 1
        G[u-1][v-1] += 1
    min_flow = float("inf")
    for u in range(1,V):
        min_flow = min(min_flow, ford_fulkerson(G,0,u))
    return min_flow

print(main())