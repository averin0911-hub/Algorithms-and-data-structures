import heapq

N, M = map(int, input().split())
edges = [dict() for _ in range(N + 1)]

all_zdaniya = set(i for i in range(1, N + 1))

for _ in range(M):
    node1, node2, dist = map(int, input().split())

    edges[node1][node2] = dist
    edges[node2][node1] = dist

best_zdanie = None
min_max_dist = float('inf')

for start in range(1, N + 1):

    heap = [(0, start)]
    heapq.heapify(heap)
    dict_dist = {start: 0}
    processed = set()

    current_max = 0
    while len(heap) != 0:
        current_dist, current_zdanie = heapq.heappop(heap)

        if current_zdanie in processed:
            continue

        current_max = max(current_max, current_dist)

        processed.add(current_zdanie)

        for neighbour in edges[current_zdanie].keys():

            new_dist = current_dist + edges[current_zdanie][neighbour]
            if neighbour not in dict_dist or new_dist < dict_dist[neighbour]:
                dict_dist[neighbour] = new_dist
                heapq.heappush(heap, (new_dist, neighbour))

    if processed != all_zdaniya: # Если существуют отдельные здания и граф не связан
        best_zdanie = 1
        break

    if current_max < min_max_dist:
        best_zdanie = start
        min_max_dist = current_max

print(best_zdanie)