import heapq

N, s, t = map(int, input().split())

edges = [dict() for _ in range(N + 1)]
for i in range(1, N + 1):
    for j, dist in zip(range(1, N + 1), list(map(int, input().split()))):
        if i == j or dist == -1:
            continue
        edges[i][j] = dist

heap = [(0, s)]
dict_dist = [float('inf')] * (N + 1)
processed = [False] * (N + 1)

path_is_exist = False
while heap:
    curr_dist, curr_node = heapq.heappop(heap)

    if processed[curr_node] == True:
        continue
    processed[curr_node] = True

    if curr_node == t:
        path_is_exist = True
        break

    for neighbour in edges[curr_node].keys():

        new_dist = curr_dist + edges[curr_node][neighbour]
        if new_dist < dict_dist[neighbour]:
            dict_dist[neighbour] = new_dist
            heapq.heappush(heap, (new_dist, neighbour))

if path_is_exist:
    print(dict_dist[t])
else:
    print(-1)