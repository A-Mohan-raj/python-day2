n = int(input())
temp = n
s = 0
p = 1

while temp:
    d = temp % 10
    s += d
    p *= d
    temp //= 10

if s % 2 == 0 and p % 3 == 0:
    print("VALID")
else:
    print("INVALID")
