n = int(input())
k = int(input())
steps = n // k
if n % k != 0:
    steps += 1
print(steps)
