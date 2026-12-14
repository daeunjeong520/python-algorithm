import math

def solution(brown, yellow):
    for i in range(1, math.isqrt(yellow)+1):
        if yellow % i == 0:
            w, h = yellow // i, i
            if w * 2 + h * 2 + 4 == brown:
                return [w + 2, h + 2]
    
print(solution(10, 2))
print(solution(8, 1))
print(solution(24, 24))