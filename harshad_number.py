# 24. Determine if a number is a Harshad number (divisible by the sum of its digits)
num = int(input("Enter a number: "))

# Find the sum of digits
sum_digits = sum(int(digit) for digit in str(num))

# Check if it is a Harshad number
if num % sum_digits == 0:
    print(num, "is a Harshad number")
else:
    print(num, "is not a Harshad number")