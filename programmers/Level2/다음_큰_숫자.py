def count_one(n):
    cnt = 0
    while n > 0:
        cnt += n % 2
        n //= 2
    return cnt

def solution(n):
    target = count_one(n)
    i = n+1
    while count_one(i) != target:
        i += 1
    return i


print(solution(78))
print(solution(15))