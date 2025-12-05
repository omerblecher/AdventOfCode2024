from collections import defaultdict

# Read and parse the graph
graph = defaultdict(set)
with open(r"C:\code\AdventOfCode2024\day23\input.txt") as f:
    for line in f:
        a, b = line.strip().split('-')
        graph[a].add(b)
        graph[b].add(a)

# Count 3-node cycles (triangles)
visited = set()
triangle_count = 0

for a in graph:
    for b in graph[a]:
        if a >= b:
            continue  # avoid duplicate undirected edges
        for c in graph[b]:
            if c == a or b >= c:
                continue
            if c in graph[a]:
                # Triangle a-b-c found
                triangle = tuple(sorted([a, b, c]))
                if triangle not in visited:
                    visited.add(triangle)
                    if a.startswith('t') or b.startswith('t') or c.startswith('t'):
                        triangle_count += 1

print("Number of 3-vertex cycles with at least one 't' vertex:", triangle_count)
