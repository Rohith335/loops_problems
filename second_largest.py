# 17. Find the Second Largest Number from a list [10, 45, 23, 89, 67]
num=[10, 45, 23, 89, 67]
largest=max(num)
second_largest=0
for x in num:
    if x>second_largest and x<largest:
        second_largest=x
print("The second largest number is:", second_largest)
