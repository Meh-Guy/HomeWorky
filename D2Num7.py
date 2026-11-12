
target_x = int(input())
target_y = int(input())

x = 0
y = 0
count = 0

while True:
    direction = input()

    if direction == "стоп":
        break

    steps = int(input())

    if direction == "север":
        y += steps
    elif direction == "юг":
        y -= steps
    elif direction == "восток":
        x += steps
    elif direction == "запад":
        x -= steps

    count += 1

    if x == target_x and y == target_y:
        break

print(count)
