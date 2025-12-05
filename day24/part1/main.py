from collections import defaultdict, deque
import re

# Read the input file
with open(r"C:\code\AdventOfCode2024\day24\input.txt", "r") as f:
    content = f.read()

# Split into initial wire values and operations
parts = content.strip().split("\n\n")

# Parse initial values
wire_values = {}
for line in parts[0].strip().splitlines():
    wire, val = line.strip().split(": ")
    wire_values[wire] = int(val)

# Build dependency graph
dependencies = defaultdict(set)
dependents = defaultdict(list)
ops = {}
outputs = set()

for line in parts[1].strip().splitlines():
    left, out = line.strip().split(" -> ")
    out = out.strip()
    outputs.add(out)

    m = re.match(r"(\w+) (AND|OR|XOR) (\w+)", left)
    if m:
        a, op, b = m.groups()
        ops[out] = (a, b, op)
        for dep in (a, b):
            if not dep.isdigit():
                dependencies[out].add(dep)
                dependents[dep].append(out)

# Topological sort
queue = deque([node for node in wire_values if node in dependents])
while queue:
    node = queue.popleft()
    for dependent in dependents[node]:
        if dependent in wire_values:
            continue
        if all(dep in wire_values for dep in dependencies[dependent]):
            a, b, op = ops[dependent]
            va = wire_values[a] if a in wire_values else int(a)
            vb = wire_values[b] if b in wire_values else int(b)
            if op == "AND":
                wire_values[dependent] = va & vb
            elif op == "OR":
                wire_values[dependent] = va | vb
            elif op == "XOR":
                wire_values[dependent] = va ^ vb
            queue.append(dependent)

# Extract and sort z wires
z_wires = sorted([w for w in wire_values if w.startswith("z")], key=lambda w: int(w[1:]))
binary_string = "".join(str(wire_values[w]) for w in z_wires)
decimal_value = int(binary_string[::-1], 2)  # z00 is the LSB

# Print final result
print(decimal_value)
