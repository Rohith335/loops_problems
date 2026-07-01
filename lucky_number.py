# 02. Find the Lucky Number (divisible by 7) using a loop
A=int(input("enter a number: "))
for x in range(1,A):
    if x%7==0:
        print(x,"divisible by 7")