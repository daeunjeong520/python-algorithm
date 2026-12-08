import math

def solution(left, right):
    total = 0
    for n in range(left, right+1):
        if math.isqrt(n) ** 2 == n:
            total -= n
        else:
            total += n
    return total

print(solution(13, 17))
print(solution(24, 27))