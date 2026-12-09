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

# print(len(row0))
# print(len(graph[row0[-1]])) #corner found

grid = [row0]
placed = set(placed)

for _ in range(N-1):
    prev_row = grid[-1]
    new_row = []
    for above in prev_row:
        for nb in graph[above]:
            if nb not in placed:
                new_row.append(nb)
                placed.add(nb)
                break

    grid.append(new_row)


# print(len(grid))
# print(len(placed))

pos = {}

for r in range(N):
    for c in range(N):
        pos[grid[r][c]] = (r,c)

# print(pos['1'])
# print(pos['2'])
# print(pos['3'])
# print(pos['2026'])
# print(pos)

transforms = [
    lambda r,c : (r,c),
    lambda r,c : (r,-c),
    lambda r,c : (-r,c),
    lambda r,c : (-r,-c),
    lambda r,c : (c,r),
    lambda r,c : (-c,r),
    lambda r,c : (c,-r),
    lambda r,c : (-c,-r),
]

for t in transforms:
    x1, y1 = t(*pos['1'])
    x2, y2 = t(*pos['2'])
    x3, y3 = t(*pos['3'])
    dx = 47 - x1
    dy = 30 - y1
    if (x2+dx, y2+dy) == (29,59) and (x3+dx, y3+dy) == (56,35):
        x,y= t(*pos['2026'])     
        print(f"{x + dx},{y + dy}")






