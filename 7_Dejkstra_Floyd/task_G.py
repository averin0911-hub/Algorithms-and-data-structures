N = int(input())

data = [[0] * N for _ in range(N)]
for i in range(N):
    for j, dist in zip(range(N), list(map(int, input().split()))):
        data[i][j] = dist

for k in range(N):
    for i in range(N):
        for j in range(N):
            data[i][j] = min(data[i][k] + data[k][j], data[i][j])

minim = float('inf')
for i in range(N):
    for j in range(N):
        if i == j and data[i][j] < 0:
            minim = -1
            break
        if i != j:
            minim = min(minim, data[i][j])
    if minim == -1:
        break

print(minim)