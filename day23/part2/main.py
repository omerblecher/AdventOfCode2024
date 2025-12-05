from collections import defaultdict

# Build the undirected graph
graph = defaultdict(set)
with open(r"C:\code\AdventOfCode2024\day23\input.txt") as f:
    for line in f:
        a, b = line.strip().split('-')
        graph[a].add(b)
        graph[b].add(a)

# Bron–Kerbosch algorithm with pivoting to find maximal cliques
def bron_kerbosch(R, P, X):
    global max_clique
    if not P and not X:
        if len(R) > len(max_clique):
            max_clique = R
        return
    u = max(P.union(X), key=lambda node: len(graph[node]))
    for v in P - graph[u]:
        bron_kerbosch(R | {v}, P & graph[v], X & graph[v])
        P.remove(v)
        X.add(v)

# Run the algorithm
max_clique = set()
bron_kerbosch(set(), set(graph.keys()), set())

# Output
result = sorted(max_clique)
print(','.join(result))
