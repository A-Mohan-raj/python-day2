b = int(input())
d = int(input())

if b < 20:
    print(0)
else:
    hours = 0
    while b >= 20:
        b -= d
        hours += 1
    print(hours)
