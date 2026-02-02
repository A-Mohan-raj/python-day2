n = int(input())
last = n % 10

temp = n
while temp >= 10:
    temp //= 10

if temp != 0 and last % 2 == 0:
    print("VALID")
else:
    print("INVALID")
