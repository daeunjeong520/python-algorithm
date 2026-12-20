def solution(n):
    num = 1
    for i in range(1, 11):
        num *= i
        if num == n:
            return i
        elif num > n:
            return i-1

def solution2(n):
    i, fact = 1, 1
    while fact * (i+1) <= n:   # 다음껄 곱해도 n이하이면 계속
        i += 1
        fact *= i
    return i

print(solution2(3628800))
print(solution2(7))