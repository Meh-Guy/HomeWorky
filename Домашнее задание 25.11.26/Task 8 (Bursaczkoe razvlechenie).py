
n = int(input())

while True:
    first = n

    while first >= 10:
        first //= 10

    n *= first

    if n > 1000000000:
        break

    first = n

    while first >= 10:
        first //= 10

    if first == 1:
        break

print(n)
