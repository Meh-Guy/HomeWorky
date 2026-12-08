s = input()

first = ""

for letter in s:
    first = letter
    break

if first == "а":
    print("ДА")
else:
    print("НЕТ")