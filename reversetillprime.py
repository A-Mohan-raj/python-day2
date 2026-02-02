n = int(input())
rev = 0

while n:
    rev = rev * 10 + n % 10
    n //= 10

if rev < 2:
    print("NOT PRIME")
else:
    for i in range(2, rev):
        if rev % i == 0:
            print("NOT PRIME")
            break
    else:
        print("PRIME")
