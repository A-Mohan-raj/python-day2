b = int(input())

if b < 10000:
    rate = 0.03
elif b <= 50000:
    rate = 0.05
else:
    rate = 0.07

print((b * rate) / 12)
