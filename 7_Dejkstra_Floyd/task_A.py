import heapq

N, S, F = map(int, input().split())

edges = dict({i:dict() for i in range(1, N + 1)})

for i in range(1, N + 1): # Заполняю список смежности
    for j, w in zip(range(1, N + 1), map(int, input().split())):
        if w == 0 or w == -1:
            continue
        edges[i][j] = w

dict_dist = {S: 0}
heap = [(0, S)]
processed = set() # Обработанные

path_is_exist = False
while len(heap) != 0:
    current_dist, current_node = heapq.heappop(heap)

    if current_node in processed: # Если из кучи достали обработанный узел
        continue

    processed.add(current_node)

    if current_node == F:
        path_is_exist = True
        break

    for neigbour in edges[current_node].keys():

        new_distance = current_dist + edges[current_node][neigbour]
        if neigbour not in dict_dist or new_distance < dict_dist[neigbour]:
            dict_dist[neigbour] = new_distance
            heapq.heappush(heap, (new_distance, neigbour))

if path_is_exist:
    print(dict_dist[F])
else:
    print(-1)
