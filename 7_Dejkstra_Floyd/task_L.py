n, m, k = map(int, input().split())

init_matrix = [[float('inf')] * (n + 1) for _ in range(n + 1)]
reys_number = dict()
pred = [[-1] * (n + 1) for _ in range(n + 1)]

for i in range(n + 1):
    init_matrix[i][i] = 0

for i in range(1, m + 1):
    city1, city2, weight = map(int, input().split())

    if init_matrix[city1][city2] != float('inf'):
        if init_matrix[city1][city2] < weight:
            init_matrix[city1][city2] = weight
            reys_number[(city1, city2)] = i
    else:
        reys_number[(city1, city2)] = i
        init_matrix[city1][city2] = weight
        pred[city1][city2] = city1

ture = list(map(int, input().split()))

for k in range(1, n + 1):
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if init_matrix[i][k] != float('inf') and init_matrix[k][j] != float('inf'):
                if init_matrix[i][j] == float('inf'):
                    init_matrix[i][j] = init_matrix[i][k] + init_matrix[k][j]
                    pred[i][j] = pred[k][j]
                else:
                    if init_matrix[i][k] + init_matrix[k][j] > init_matrix[i][j]:
                        init_matrix[i][j] = init_matrix[i][k] + init_matrix[k][j]
                        pred[i][j] = pred[k][j]


cycles = []
for i in range(1, n + 1): # Ищу циклы
    if init_matrix[i][i] != 0:
        cycles.append(i)


infinitely_kind = False
for k in cycles: # Проверяю существует ли маршрут через цикл (если да, то солист бесконечно жирнеет)

    for i in range(len(ture) - 1):
        if init_matrix[ture[i]][k] != float('inf') and init_matrix[k][ture[i + 1]] != float('inf'):
            print("infinitely kind")
            exit()


res_tures = []
for i in range(len(ture) - 1):

    reversed_path = []
    curr_city = ture[i + 1]
    while curr_city != -1:
        reversed_path.append(curr_city)
        curr_city = pred[ture[i]][curr_city]
    path = reversed_path[::-1]

    for j in range(len(path) - 1):
        res_tures.append(str(reys_number[(path[j], path[j + 1])]))

print(len(res_tures))
print(' '.join(res_tures))


