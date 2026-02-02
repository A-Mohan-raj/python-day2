n = int(input())
temp = n
s = 0

while temp:
    d = temp % 10
    f = 1
    for i in range(1, d+1):
        f *= i
    s += f
    temp //= 10

print("STRONG" if s == n else "NOT STRONG")
