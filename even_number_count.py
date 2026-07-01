# 10. Count the number of Even Numbers between 1 to 10
count = 0
for x in range(1,11):
    if x%2==0:
        count=count+1
print(count)