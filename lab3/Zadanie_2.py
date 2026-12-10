
from dimacs import *

class Node:
    def __init__(self):
        self.edges = {}
        self.active = True

    def addEdge(self, to, weight):
        self.edges[to] = self.edges.get(to, 0) + weight

    def delEdge(self, to):
        del self.edges[to]


# scalanie wierzcholka y do wierzcholka x
def mergeVertices(G, x, y):

    for z, weight in list(G[y].edges.items()):

        if z == x:
            continue

        # przenosimy polaczenia y-z na x-z
        G[x].addEdge(z, weight)
        G[z].addEdge(x, weight)

        # usuwamy polaczenie z y
        G[z].delEdge(y)

    # usuwamy krawedz pomiedzy x i y
    G[x].edges.pop(y, None)

    G[y].edges.clear()
    G[y].active = False


# jedna faza algorytmu Stoera-Wagnera
def minimumCutPhase(G):

    active = [
        v for v in range(1, len(G))
        if G[v].active
    ]

    S = set()
    weights = {v: 0 for v in active}

    prev = None

    for i in range(len(active)):

        # wybeuramy wierzcholek najslinije
        # polaczony ze zbiorem S
        v = max(
            (u for u in active if u not in S),
            key=lambda u: weights[u]
        )

        S.add(v)

        # ostatni wierzcholek tej fazy
        if i == len(active) - 1:

            cut = weights[v]

            # scalamy ostatnie dwa wierzcholki
            mergeVertices(G, prev, v)

            return cut

        # aktualizujemy wagi polaczen ze zbiorem S
        for u, weight in G[v].edges.items():
            if u not in S:
                weights[u] += weight

        prev = v



def stoer_wagner(G):

    active_count = len(G) - 1

    if active_count <= 1:
        return 0

    result = float('inf')

    while active_count > 1:

        cut = minimumCutPhase(G)

        result = min(result, cut)
        active_count -= 1

    return result



V, L = loadWeightedGraph("clique100")

G = [Node() for _ in range(V + 1)]

for x, y, c in L:
    G[x].addEdge(y, 1)
    G[y].addEdge(x, 1)

edge_connectivity = stoer_wagner(G)

print("Spojnosc krawedziowa grafu clique 100 :", edge_connectivity)
