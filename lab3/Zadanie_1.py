#Przypisując kazdej krawedzi wage 1, spojnowsc krawedziowa da sie znalezc
#przy uzyciu algorytmu Forda-Fulkersona, poniewaz z Tw. Mengera:
#Minimalna ilość krawędzi które należy usunąć by zadane wierzchołki s, t znalazły 
#się w różnych komponentach spójnych jest równa ilości krawędziowo rozłącznych 
#ścieżek pomiędzy s i t
from dimacs import *

#Ford-Fulkerson:
def fordfurkerson(G, s, t):
    n = len(G)

    residual = [[0]*n for _ in range(n)]

    for i in range(n):
        for j, c in G[i]:
            residual[i][j] = c
    max_flow = 0
    
    def dfs(v, t):
        nonlocal parent, visited
        visited[v] = True
       
        if v == t:
            return True
        for u in range(n):
            if visited[u] == False and residual[v][u] > 0:
                parent[u] = v
        
                if dfs(u, t):
                    return True
        return False
    
    while True:
        parent = [-1]*n
        visited = [False]*n
        tmp_t = t
        min_cap = float('inf')
        
        if dfs(s, t):
            #print_path(parent, 5, 0)#akutalnie znaleziona sciezka
            while tmp_t != s:#szukanie najmniejszej wagi krawedzi na sciezce ktora znalazl dfs
                                #(bootleneck)
                min_cap = min(min_cap, 
                              residual[parent[tmp_t]][tmp_t])
                tmp_t = parent[tmp_t]
            tmp_t = t
            while tmp_t != s:#zmiana wag krawedzi
                residual[parent[tmp_t]][tmp_t] -= min_cap
                residual[tmp_t][parent[tmp_t]] += min_cap#krawedz wsteczna
                tmp_t = parent[tmp_t]
            max_flow += min_cap
            '''for i in range(n):
                print(residual[i])'''
        else:
            break
    return max_flow

V, L = loadWeightedGraph("g1")
g1 = [[] for _ in range(V + 1)]

#tworzenie listy sasiedztwa:
#(podmieniajac przepustowosci na 1)
for u, v, c in L:
    g1[u].append((v, 1))
    g1[v].append((u, 1))

edge_connectivity = float('inf')

for t in range(2, V + 1):#sprawdzamu przepustowosc od 1 do kazdego innnego
    flow = fordfurkerson(g1, 1, t)
    edge_connectivity = min(edge_connectivity, flow)
    
print("Spkojnosc krawedziowa dla gfrafu g1: ", edge_connectivity)

    