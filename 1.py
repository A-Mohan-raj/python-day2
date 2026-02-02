n = int(input())
temp = n
digits = []

while temp > 0:
    digits.append(temp % 10)
    temp //= 10

digits.reverse()
mid = len(digits) // 2

if sum(digits[:mid]) == sum(digits[mid:]):
    print("BALANCED")
else:
    print("NOT BALANCED")
