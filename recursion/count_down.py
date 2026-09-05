def count(n):
    if n==0:
        return 
    print(n)
    count(n-1)
    print("Done ",n)

count(5)

# output------

# 5
# 4
# 3
# 2
# 1
# Done  1
# Done  2
# Done  3
# Done  4
# Done  5

# i know the  "Done" line surprising 
# so think harder how did it came out this way
