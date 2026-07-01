# 14. Count the number of Uppercase Letters in the string "PyThOnPrOgRaM"
A="PyThOnPrOgRaM"
count=0
for x in A:
    if x.isupper():
        count=count+1
print("The number of uppercase letters in the string is:", count)