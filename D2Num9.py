
n = int(input())

mistakes = 0
count = 0

while mistakes < n:
    s = input()

    if count % 4 == 0:
        expected = "раз"
    elif count % 4 == 1:
        expected = "два"
    elif count % 4 == 2:
        expected = "три"
    else:
        expected = "четыре"

    if s == expected:
        count += 1
    else:
        print("Правильных отсчётов было", count, "но теперь вы ошиблись.")

        mistakes += 1
        count = 0

        if mistakes == n:
            print("На сегодня хватит.")
