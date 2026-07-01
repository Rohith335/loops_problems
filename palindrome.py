# 16. Check if a given string ("madam") is a Palindrome using a loop
A="madam"
B=""
for x in A:
    x[0:6]
    B=x+B
if B == A:
    print("palindrome")
else:
    print("not palindrome")
# for x in A:
#     x[0:6]
#     B=x+B
# print(B)