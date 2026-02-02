l = float(input())
p = float(input())
amt = int(l * p)

if amt % 10 <= 4:
    print(amt - amt % 10)
else:
    print(amt + (10 - amt % 10))
