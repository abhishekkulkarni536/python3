a=int(input('Enter ur marks: '))
b=int(input('Enter ur total marks: '))

c=(a/b)*100
if b > a:
    if c >= 90: grade="A"

    elif c >= 80: grade="B"
    elif c >= 70: grade="C"
    elif c >= 40: grade="D"

    else: grade="fail"
    print(grade)

else : print("enter vailide marks")