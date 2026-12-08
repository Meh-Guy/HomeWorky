s1 = input()
s2 = input()

last = ""
first = ""

for letter in s1:
    last = letter

for letter in s2:
    first = letter
    break

if last == first:
    print("ВЕРНО")
else:
    print("НЕВЕРНО")
