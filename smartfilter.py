n = int(input())
s = 0

while n:
    d = n % 10
    if d in (2, 3, 5, 7):
        s += d
    n //= 10

print(s)
