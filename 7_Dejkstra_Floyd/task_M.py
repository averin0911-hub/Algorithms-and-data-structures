import heapq

n, m = map(int, input().split())

edges = [dict() for _ in range(n + 1)]
for _ in range(m):
    city1, city2, t, w = map(int, input().split())
    w = (w - 3 * 10 ** 6) // 100

    edges[city1][city2] = (w, t)
    edges[city2][city1] = (w, t)

heap = [(-10**7, 0, 1, [False] * (n + 1))]


ans = 0
while len(heap) != 0:
    curr_w, curr_t, curr_city, visited = heapq.heappop(heap)
    curr_w = -curr_w
    visited[curr_city] = True

    if curr_city == n:
        ans = curr_w
        break


    for neighbour in edges[curr_city].keys():
        if visited[neighbour] != True and curr_t + edges[curr_city][neighbour][1] <= 1440 and edges[curr_city][neighbour][0] >= 0:
            new_w = min(curr_w, edges[curr_city][neighbour][0])

            heapq.heappush(heap, (-new_w, edges[curr_city][neighbour][1] + curr_t, neighbour, visited.copy()))

print(ans)

