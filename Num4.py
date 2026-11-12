n = int(input())

number = 1
row = 1

while number <= n:
    count = 0

    while count < row and number <= n:
        if count > 0:
            print(" ", end="")

        print(number, end="")
        number += 1
        count += 1

    print()
    row += 1
