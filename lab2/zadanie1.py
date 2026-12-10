#1.przepisujemy pierwotny graf z listy na macierz sasiedztwa grafu residualnego
#2.szukamy czy w grafie residualnym istnieje sciezka z s do t o dodatniej pojemnosci residualnej
#3.po znalezieniu takiej sciezki i zapisaniu do tablicy parent skad przyszlismt do i-tego wierzcholka 
#szukamy krawedzi o najmniejszej wadze (min_cap = bootleneck)
#4.dla kazdej krawedzi (u, v) uzytej w sciezce zmieniamy wage residual[u][v] -= min_cap
#                                                        oraz residual[v][u] += min_cap
#5.do ostatecznego wyniku dodajemy znaleziont wczesniej min_cap 
#kroki 2 - 5 powtarzamy tak dlugo jak da sie znalezc jakas sciezke z s -> t

#Ford-Fulkerson:
def print_path(parent, t, s):
    print(t, end=" ")
    if t == s: 
        print("\n")
        return
    
    print_path(parent, parent[t], s)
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

from collections import deque
#Edmonds-Karp:
def edmondskarp(G, s, t):
    n = len(G)

    residual = [[0]*n for _ in range(n)]

    for i in range(n):
        for j, c in G[i]:
            residual[i][j] = c
    max_flow = 0
    
    def bfs(v, t):
        nonlocal parent, visited
        visited[v] = True

        que = deque()
        que.append(v)
        while que:
            v = que.popleft()

            if v == t:
                break

            for u in range(n):
                if visited[u] == False and residual[v][u] > 0:
                    que.append(u)
                    parent[u] = v
                    visited[u] = True
        if parent[t] != -1:
            return True
        return False
    while True:
        parent = [-1]*n
        visited = [False]*n
        tmp_t = t
        min_cap = float('inf')
        
        if bfs(s, t):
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




G = [
    [(1, 10), (2, 8)],          # 0 = źródło s
    [(2, 5), (3, 5), (4, 7)],   # 1
    [(3, 6), (4, 4)],           # 2
    [(5, 8)],                   # 3
    [(3, 3), (5, 10)],          # 4
    []                          # 5 = ujście t
]
print(edmondskarp(G, 0, 5))