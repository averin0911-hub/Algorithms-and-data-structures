import heapq

N = int(input())
costs = [-1] + list(map(int, input().split()))

M = int(input())

edges = [dict() for _ in range(N + 1)]

for _ in range(M):
    city1, city2 = map(int, input().split())

    edges[city1][city2] = costs[city1]
    edges[city2][city1] = costs[city2]

heap = [[0, 1]]
dict_cost = {1: 0} # Словарь стоимость доезда до этого города
processed = set()
path_is_exist = False
while len(heap) != 0:
    current_cost, current_city = heapq.heappop(heap)

    if current_city in processed:
        continue

    processed.add(current_city)

    if current_city == N:
        path_is_exist = True
        break

    for neighbour in edges[current_city].keys():

        new_cost = current_cost + edges[current_city][neighbour]
        if neighbour not in dict_cost or new_cost < dict_cost[neighbour]:
            dict_cost[neighbour] = new_cost
            heapq.heappush(heap, [new_cost, neighbour])

if path_is_exist:
    print(dict_cost[N])
else:
    print(-1)
