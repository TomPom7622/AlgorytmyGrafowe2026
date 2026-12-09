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

        for i, (v,w,rev) in enumerate(G[u]):
            if not vis[v] and w > 0:
                vis[v] = True
                parent[v] = (u,i)
                if v == t:
                    return True
                q.append(v)
    return False

def ford_fulkerson(G, source, sink):
    n = len(G)

    rG = [ [e[:] for e in u] for u in G ]
    parent = [ None for _ in range(n)]
    max_flow = 0

    while bfs(rG, source, sink, parent):
        path_flow = float("inf")
        v = sink
        
        while v != source:
            u,idx = parent[v]
            path_flow = min(path_flow, rG[u][idx][1])
            v = u

        v = sink
        while v != source:
            u,idx = parent[v]
            rev = rG[u][idx][2]
            rG[u][idx][1] -= path_flow
            rG[v][rev][1] += path_flow
            v = u

        max_flow += path_flow

    return max_flow

def main():
    (V, L) = loadDirectedWeightedGraph("flow\\worstcase")
    G=[ [] for _ in range(V)]
    for v,u,w in L:
        G[v-1].append([u-1,w,len(G[u-1])])
        G[u-1].append([v-1,0,len(G[v-1])])
    return ford_fulkerson(G,0,V-1)

print(main())