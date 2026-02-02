amt = int(input())

if amt < 1000:
    print(amt)
elif amt < 3000:
    print(int(amt * 0.9))
elif amt < 5000:
    print(int(amt * 0.8))
else:
    print(int(amt * 0.7))
