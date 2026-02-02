h = int(input())
if h <= 2:
    print(h * 20)
elif h <= 5:
    print(2*20 + (h-2)*15)
else:
    print(2*20 + 3*15 + (h-5)*10)
