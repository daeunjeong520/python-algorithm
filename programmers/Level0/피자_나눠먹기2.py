import math

def solution(n):
    return math.lcm(6, n) // 6

print(solution(6))
print(solution(10))
print(solution(4))