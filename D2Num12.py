
n = int(input())

prev_hash = 0
answer = -1

for i in range(n):
    block = int(input())

    h = block % 256
    r = (block // 256) % 256
    m = block // (256 * 256)

    expected = (37 * (m + r + prev_hash)) % 256

    if answer == -1:
        if h >= 100 or h != expected:
            answer = i

    prev_hash = h

print(answer)
