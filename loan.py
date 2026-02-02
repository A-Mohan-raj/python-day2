cgpa = float(input())
att = int(input())
arrears = int(input())

if cgpa >= 7.0 and att >= 75 and arrears == 0:
    print("ELIGIBLE")
else:
    print("NOT ELIGIBLE")
