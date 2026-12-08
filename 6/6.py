from collections import defaultdict,deque


with open("input.txt") as f:
    text = [i.strip().split('-') for i in f.readlines() if i.strip()]

parsed = []
for node,right in text:
    neighbor = right.split(',')
    parsed.append((node,neighbor))

graph = defaultdict(set)
queue = deque()
visited =set()

for node, neighbor in parsed:
    for nb in neighbor:
        graph[node].add(nb)
        graph[nb].add(node)


for node,neighbor in graph.items():
    if(len(neighbor)<4):
        queue.append(node)
        visited.add(node)

# print(len(graph))
# print(len(queue))

center = None

while queue:
    center = queue.popleft()
    for nb in graph[center]:
        if nb not in visited:
            visited.add(nb)
            queue.append(nb)

# print(center)
N = int(len(graph) ** 0.5)
corner = 0
for node, neighbors in graph.items():
    if len(neighbors) == 2:
        corner = node
        break
row0 = [corner]
placed = [corner]
second = list(graph[corner])[0]
row0.append(second)
placed.append(second)

while len(row0) < N:
    curr = row0[-1]
    for nb in graph[curr]:
        if nb not in placed and len(graph[nb])<4:
            row0.append(nb)
            placed.append(nb)
            break

print(len(row0))
print(len(graph[row0[-1]]))


