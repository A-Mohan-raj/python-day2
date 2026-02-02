n = int(input())
has_zero = False
temp = n

while temp:
    if temp % 10 == 0:
        has_zero = True
    last = temp % 10
    temp //= 10

if has_zero and last == 5:
    print("OPEN")
else:
    print("LOCKED")
