import heapq

N, E = map(int, input().split())
departure_and_arrive_time = [dict() for _ in range(N + 1)] 
# {текущая_станция: {следующая_станция: {[(время_отправления, время_прибытия), ...]}, ...}
# , ...}

M = int(input())
for _ in range(M):
    sp = list(map(int, input().split()))

    for i in range(1, len(sp) - 2, 2):
        station = sp[i] # станция
        departure_t = sp[i + 1] # Время прибытия
        next_station = sp[i + 2] # Следующая станция
        arrive_t = sp[i + 3] # Время прибытия

        if next_station not in departure_and_arrive_time[station]:
            departure_and_arrive_time[station][next_station] = [(departure_t, arrive_t)]
        else:
            departure_and_arrive_time[station][next_station].append((departure_t, arrive_t))



heap = [(0, 1)]
heapq.heapify(heap)

dict_dep_time = [float('inf')] * (N + 1)
dict_dep_time[1] = 0

processed_station = [False] * (N + 1)
path_is_exist = False

while len(heap) != 0:
    cur_dep_t, curr_st = heapq.heappop(heap)

    if processed_station[curr_st]:
        continue
    processed_station[curr_st] = True

    if curr_st == E: 
        path_is_exist = True
        break

    for neighbour in departure_and_arrive_time[curr_st].keys(): # Перебираем все возможные направления с этой станции

        best_dep_t = None # Время прибыития самой быстрой электрички в данном напрвлении
        for arr_t, dep_t in departure_and_arrive_time[curr_st][neighbour]:
            if cur_dep_t > arr_t: # Комманда опаздала на этот поезд (поезд ушёл)
                continue

            if best_dep_t == None or dep_t < best_dep_t: # Выбираем самый быстрый поезд в направление neighbour
                best_dep_t = dep_t

        if best_dep_t != None: # Если они не опаздали на поезд
            if best_dep_t < dict_dep_time[neighbour]: # релаксация
                dict_dep_time[neighbour] = best_dep_t
                heapq.heappush(heap, (best_dep_t, neighbour))

if path_is_exist:
    print(dict_dep_time[E])
else:
    print(-1)
        











# 7 2
# 3
# 4 1 1 3 2 4 10 5 20
# 3 5 10 4 15 2 40
# 6 1 2 3 5 4 7 7 9 5 15 6 20 2 30
# 30