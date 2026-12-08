def solution(n):
    cnt = 0
    while n > 1:
        if cnt == 500:
            return -1
        n = n // 2 if n % 2 == 0 else n * 3 + 1
        cnt += 1
    return cnt

print(solution(6))
print(solution(16))
print(solution(626331))