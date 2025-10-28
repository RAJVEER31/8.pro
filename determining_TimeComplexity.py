def myfunction(n):
    for i in range(0,n+1):
        print("First Loop")
    j = 1
    while(j <= n + 1):
        print("Second Loop ",j)
    j=j*2
    for i in range(0,100):
        print("Third loop")
    return
# The time complexity of the function can be analyzed as follows:
# 1. The first loop runs from 0 to n, which takes O(n) time.
# 2. The second loop is a while loop that doubles j each time until j exceeds n + 1. This loop runs in O(log n) time.
# 3. The third loop runs a fixed number of times (100), which takes O(1) time.