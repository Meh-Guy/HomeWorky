s = input()

count = 0

for letter in s:
    count += 1

    if count == 5:
        print(letter)
        break

if count < 5:
    print("НЕТ")