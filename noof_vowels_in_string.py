# 05. Count the number of Vowels in a given string
m=str(input("enter string: "))
vowels="aeiouAEIOU"
count=0
for x in m:
    if x in vowels:
        count=count+1
print("number of vowels:",count)
