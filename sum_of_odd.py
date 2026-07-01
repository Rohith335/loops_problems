# 19. Find the Sum of Odd Numbers from 1 to 50
count=0
for x in range(0,51):
    if x%2==1:
        count=count+x
print(count)