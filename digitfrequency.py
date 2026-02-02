n = int(input())
d = int(input())
count = 0

while n:
    if n % 10 == d:
        count += 1
    n //= 10

print(count)
