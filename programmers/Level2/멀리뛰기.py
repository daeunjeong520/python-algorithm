# TODO: 한번 더 보기(2026.12.16 TUE)
def solution(n):
    if n <= 2:
        return n
    cnt = [0] * (n+1)
    cnt[1], cnt[2] = 1, 2
    for i in range(3, n+1):
        cnt[i] = cnt[i-1] + cnt[i-2]
    return cnt[n] % 1234567


print(solution(4))
print(solution(3))