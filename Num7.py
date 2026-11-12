
n = int(input())

s = 0

for i in range(1, n + 1):
    power = 0

    for j in range(1, i + 1):
        if i % 2 == j % 2:
            power += j

    s += i ** power

print(s)

