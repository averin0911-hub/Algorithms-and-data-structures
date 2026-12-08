from collections import deque

N = int(input())
edges = [[] for _ in range(N)]

for i in range(N):
    line = list(map(int, input().split()))

    for j in range(N):
        if i != j and line[j] != 0:
            edges[i].append(j)

res_matrix = [[0] * N for _ in range(N)]
for i in range(N):
    res_matrix[i][i] = 1


for start in range(N):
    visited = {start}
    q = deque()
    q.append(start)

    while len(q) != 0:
        current_node = q.popleft()

        for neighbour in edges[current_node]:
            if neighbour not in visited:
                visited.add(neighbour)
                res_matrix[start][neighbour] = 1
                q.append(neighbour)


for line in res_matrix:
    print(*line)