import heapq

N, S, F = map(int, input().split())

edges = {node: dict() for node in range(1, N + 1)}

for begin in range(1, N + 1):
    for end, dist in zip(range(1, N + 1), map(int, input().split())):
        if dist == 0 or dist == -1:
            continue

        edges[begin][end] = dist

heap = [[0, S]]
dist_dict = {S: 0}
prev_dict = {S: -1}
processed = set()

path_is_exist = False
while len(heap) != 0:
    current_dist, current_node = heapq.heappop(heap)

    if current_node in processed:
        continue

    processed.add(current_node)

    if current_node == F:
        path_is_exist = True
        break

    for neighbour in edges[current_node].keys():

        new_dist = current_dist + edges[current_node][neighbour]
        if neighbour not in dist_dict or new_dist < dist_dict[neighbour]:
            dist_dict[neighbour] = new_dist
            heapq.heappush(heap, [new_dist, neighbour])
            prev_dict[neighbour] = current_node

if path_is_exist:
    path = []

    current_node = F
    while current_node != -1:
        path.append(current_node)
        current_node = prev_dict[current_node]

    path = path[::-1]
    for node in path:
        print(node, end=' ')
else:
    print(-1)