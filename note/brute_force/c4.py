# C4. 약수 개수로 더하고 빼기
# left부터 right까지의 수 중에서, 약수의 개수가 짝수인 수는 더하고 홀수인 수는 빼기
import math

def count_divisor(n):
    cnt = 0
    i = 1
    while i * i <= n:
        if n % i == 0:
            cnt += 1
            if i != n // i:
                cnt += 1
        i += 1
    return cnt

def solution(left, right):
    total = 0
    for num in range(left, right+1):
        cnt = count_divisor(num)
        if cnt % 2 == 0:
            total += num
        else:
            total -= num
    return total

# 약수의 개수가 홀수인 수 -> 제곱수
def solution2(left, right):
    total = 0
    for num in range(left, right+1):
        x = math.isqrt(num)
        total += -num if x * x == num else num
    return total

print(solution(13, 17))
print(solution2(13, 17))