pin = int(input())
granted = False

for _ in range(3):
    if int(input()) == pin:
        granted = True
        break

print("ACCESS GRANTED" if granted else "CARD BLOCKED")
