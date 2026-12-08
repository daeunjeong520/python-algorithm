import math

# O(√n)
def solution(n):
    for x in range(1, math.isqrt(n)+1):
        if x*x == n:
            return (x+1)**2
    return -1

# O(1)
def solution2(n):
    x = math.isqrt(n)
    if x*x == n:
        return (x+1)**2
    return -1

print(solution2(121))
print(solution2(3))