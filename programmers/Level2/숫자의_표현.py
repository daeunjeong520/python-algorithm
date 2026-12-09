def solution(n):
    cnt = 0
    for i in range(1, n+1):
        total = 0
        for j in range(i, n+1):
            total += j
            if total == n:
                cnt += 1
                break
            if total > n:
                break
    return cnt


# n의 홀수 약수 개수 = 연속한 자연수의 합 개수
# 홀수약수 d   가운데(15//d)    d개를 펼치면
#    1             15               15
#    3             5               4+5+6
#    5             3             1+2+3+4+5
#    15            1         -6-5...+0+1+...+7+8
def solution2(n):
    return sum(1 for d in range(1, n+1, 2) if n % d == 0)

print(solution(15))
print(solution2(15))