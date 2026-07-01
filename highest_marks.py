# 08. Find the Highest Marks from a list [45, 78, 89, 66] using a for loop
marks=[45, 78, 89, 66]
high=0
for x in marks:
    if x>high:
        high=x
print("The highest marks are:", high)