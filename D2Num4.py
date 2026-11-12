
s = 0
count = 0

while True:
    a = int(input())

    if a == 0:
        break

    s += a
    count += 1

    if s == 10:
        break

print(count)
