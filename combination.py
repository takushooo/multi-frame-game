def factorial(n):
    res = 1
    for i in range(1, n + 1):
        res *= i
    return res

n = 3
for i in range(20):
    result = factorial(n+i-1) / (factorial(n-1) * factorial(i))
    print(str(i).zfill(2)+': '+str(result))

n = 2
for i in range(20):
    result = factorial(n+i-1) / (factorial(n-1) * factorial(i))
    print(str(i).zfill(2)+': '+str(result))