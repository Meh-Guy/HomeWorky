
import math

a = float(input())
v = float(input())

count = 0

while a - v > 0.01:
    a = math.sqrt((a - v) ** 2 + v ** 2)
    count += 1

print(count)
