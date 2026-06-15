num = int(input("enter your number."))

if num % 2 == 0:
    print("even")
else:
    print("0dd")

marks =  int(input("enter your percentage"))
if marks > 40:
    print("pass")
elif marks > 41 and marks <60:
    print("grade D")
elif marks >61 and marks < 70:
    print("grade C")
elif marks > 71 and marks < 80:
    print("grade B")
elif marks > 81 and marks < 90:
    print("grade A")
elif marks > 90 and marks < 100:
    print("grade A+")
elif marks == 100:
    print("you are the topper!")        
                    