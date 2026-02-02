n = int(input())
temp = n
s = 0
count = 0

while temp:
    s += temp % 10
    count += 1
    temp //= 10

if count == 4 and s > 15:
    print("ACCESS GRANTED")
else:
    print("ACCESS DENIED")
