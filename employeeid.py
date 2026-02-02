n = int(input())

count = 0
temp = n
while temp:
    count += 1
    temp //= 10

if count == 6 and n % 7 == 0:
    print("VALID")
else:
    print("INVALID")
