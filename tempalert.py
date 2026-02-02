n = int(input())
alert = False

for _ in range(n):
    if int(input()) > 45:
        alert = True
        break

print("ALERT" if alert else "SAFE")
