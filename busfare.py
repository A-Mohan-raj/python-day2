d = int(input())

if d <= 5:
    print(d * 10)
elif d <= 15:
    print(5*10 + (d-5)*8)
else:
    print(5*10 + 10*8 + (d-15)*6)
