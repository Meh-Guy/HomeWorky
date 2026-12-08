
s = input()

first = True

for letter in s:
    if first == False:
        print(", ", end="")

    print(ord(letter), end="")
    first = False

print()
