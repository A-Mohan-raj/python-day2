n = int(input())
temp = n
count = 0
has7 = False

while temp:
    if temp % 10 == 7:
        has7 = True
    count += 1
    temp //= 10

print("STRONG" if has7 and count >= 6 else "WEAK")
