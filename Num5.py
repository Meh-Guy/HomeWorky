
n = int(input())

best_height = -1
best_road = 0

for i in range(1, n + 1):
    m = int(input())

    h = int(input())
    min_height = h

    for j in range(m - 1):
        h = int(input())

        if h < min_height:
            min_height = h

    if min_height > best_height:
        best_height = min_height
        best_road = i

print(best_road, best_height)
