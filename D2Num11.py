
prev = int(input())

bought = False

while True:
    price = int(input())

    if price == 0:
        break

    if bought == False:
        if price > prev:
            buy = price
            bought = True

    else:
        if price < prev:
            sell = price
            print(buy, sell, sell - buy)
            break

    prev = price
