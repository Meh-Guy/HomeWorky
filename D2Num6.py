count = 0
line = 0
first = -1

while True:
    s = input()

    if s == "СТОП":
        break

    line += 1

    if "Кот" in s or "кот" in s:
        count += 1

        if first == -1:
            first = line

print(count, first)
