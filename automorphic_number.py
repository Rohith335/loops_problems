# 22. Check if a number is an Automorphic Number
A=int(input("enter the number: "))
square=A*A
x=len(str(A))
atomorphic_num=square%(10**x)
if atomorphic_num==A:
    print("Atomorphic Number")
else:
    print("Not Atomorphic Number")