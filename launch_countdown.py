# 13. Simulate a Rocket Launch Countdown from 20 to 1 and print "Launch Successful!" at the end
import time
for x in range(20,0,-1):
    time.sleep(1)
    print(x)
print("Launch Succesful!")