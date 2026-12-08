
previous = input()

while True:
    current = input()

    last = ""
    first = ""

    for letter in previous:
        last = letter

    for letter in current:
        first = letter
        break

    if last != first:
        print(current)
        break

    previous = current
