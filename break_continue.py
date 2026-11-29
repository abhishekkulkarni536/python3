a=int(input("enter 1st no.:"))
b=int(input("enter 2nd no.:"))

p= int(input("enter the range starting:"))
q= int(input("enter the range ending:"))
for n in range(p,q):
    if n % a == 0 and n % b == 0:
       print(f'the first no. divisible by {a} and {b} is: ',n)
       break


for i in range(1,5):
    for j in range(1, 5):
        if j == 3:
            continue
        print(i,j)           