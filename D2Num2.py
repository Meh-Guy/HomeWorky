
n = int(input())

found = False

for i in range(n):
    s = input()

    if "Кот" in s or "кот" in s:
        found = True

if found:
    print("МЯУ")
else:
    print("нет кота(((")
