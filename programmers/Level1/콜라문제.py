def solution(a, b, n):
    cnt = 0
    while n >= a:
        cnt += (n // a)*b
        n = (n // a)*b + (n % a)
    return cnt


print(solution(2, 1, 20))
print(solution(3, 1, 20))