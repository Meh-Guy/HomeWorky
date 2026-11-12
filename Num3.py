a = int(input())
b = int(input())
step = int(input())

for i in range(a, b + 1, step):
    for j in range(a, b + 1, step):
        print(i, "+", j, "=", i + j, end="\t")
    print()
