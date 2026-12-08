import heapq

NUM = int(input())

for _ in range(NUM):
    N, M = map(int, input().split())

    edges = [dict() for _ in range(N)]

    for i in range(M):
        node1, node2, dist = map(int, input().split())

        edges[node1][node2] = dist
        edges[node2][node1] = dist

    S = int(input())

    dist_dict = [2009000999] * N
    dist_dict[S] = 0
    heap = [[0, S]]
    processed = [False] * N

    while (len(heap) != 0):
        current_dist, current_node = heapq.heappop(heap)

        if processed[current_node] == True:
            continue

        processed[current_node] = True


        for neighbour in edges[current_node].keys():

            new_distance = current_dist + edges[current_node][neighbour]
            if new_distance < dist_dict[neighbour]:
                dist_dict[neighbour] = new_distance
                heapq.heappush(heap, [new_distance, neighbour])

    for node in range(N):
        print(dist_dict[node], end=' ')
    print()