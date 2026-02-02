amt = int(input())
notes = [500,200,100,50,20,10,1]
count = 0

for n in notes:
    count += amt // n
    amt %= n

print(count)
