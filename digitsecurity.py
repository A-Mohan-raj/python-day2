n = int(input())
temp = n
s = 0

while temp:
    s += temp % 10
    last = temp % 10
    temp //= 10

if s % 3 == 0 and last % 2 == 0:
    print("VALID")
else:
    print("INVALID")
