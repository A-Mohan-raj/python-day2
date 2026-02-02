n = int(input())
count = 0

for i in range(1, n+1):
    temp = i
    while temp:
        if temp % 10 == 4:
            break
        temp //= 10
    else:
        count += 1

print(count)
