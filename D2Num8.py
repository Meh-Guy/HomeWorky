
n = int(input())

found = False

for i in range(n):
    s = input()

    if "Кот" in s or "кот" in s:
        found = True

    if "Пёс" in s or "пёс" in s:
        found = False

if found:
    print("МЯУ")
else:
    print("Нет кота(((")
