import math
y = int(input(''))
nums = [int(input()) for _ in range(y)]
for x in nums:
    print(math.factorial(x))