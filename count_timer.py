# 01. Implement a Countdown Timer that prints numbers from 10 to 1, then "Boom!"
import time
for x in range(10,0,-1):
    time.sleep(1)
    print(x)
print("Boom!")