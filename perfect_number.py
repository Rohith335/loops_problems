# 21. Identify if a number is a Perfect Number using a for loop
n=6
sum_f=0
for x in range(1,n):
    if n%x==0:
        sum_f=sum_f +x
if n==sum_f:
    print(n,"is a perfect number")
else:
    print(n, "is not a perfect number")
    