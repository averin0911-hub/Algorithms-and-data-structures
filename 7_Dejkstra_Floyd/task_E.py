import heapq

N = int(input()) # Кол-во деревень
d, v = map(int, input().split()) # Начальная и конечная деревни
R = int(input()) # Кол-во рейсов

edges = [dict() for _ in range(N + 1)]

for _ in range(R):
    vil_1, t1, vil_2, t2 = map(int, input().split())

    if vil_2 not in edges[vil_1]:
        edges[vil_1][vil_2] = [(t2, t1)] # Кладу время в обратном порядке так как в первую очередь меня интересует время прибытия
    else:
        edges[vil_1][vil_2].append((t2, t1))


heap = [[0, 0, d]]
dict_times = {d: 0}
processed = set()

path_is_exist = False
while len(heap) != 0:
    current_t2, current_t1, current_vil = heapq.heappop(heap)

    if current_vil in processed:
        continue

    processed.add(current_vil)

    if current_vil == v:
        path_is_exist = True
        break

    for neighbour in edges[current_vil].keys():

        best_time = None # Лучший рейс в направлении соседней деревни
        for t2_t1 in edges[current_vil][neighbour]: # Выбираем лучшее по времени прибытия рейс (ребро, так как есть кратные рёбра)

            if t2_t1[1] < current_t2: # Проверка на рейс который уже недоступен (уже ушел, бабка не успела)
                 continue
            
            if best_time == None or t2_t1[0] < best_time[0]: # Выбераем рейс, с которым мы приеем быстрее
                best_time = t2_t1

        if best_time == None: # Если бабка опаздала на все рейсы в соседнюю деревню
            continue # Смотрим другую соседнюю деревню

        if neighbour not in dict_times or best_time[0] < dict_times[neighbour]:
            dict_times[neighbour] = best_time[0]
            heapq.heappush(heap, [best_time[0], best_time[1], neighbour])

if path_is_exist:
    print(dict_times[v])
else:
    print(-1)





# 6
# 1 6
# 11
# 1 0 2 5
# 1 1 2 3
# 2 3 3 5
# 1 1 3 4
# 3 6 4 7
# 3 5 4 20
# 4 7 5 8
# 5 8 6 9
# 2 4 6 20
# 2 3 6 15
# 2 1 4 5
# 9