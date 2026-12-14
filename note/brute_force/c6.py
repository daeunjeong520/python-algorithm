# C6. 소수 만들기
# 숫자 리스트 nums에서 서로 다른 3개를 골라 더한 값이 소수인 경우(조합)
from itertools import combinations
import math

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, math.isqrt(n)+1):
        if n % i == 0:
            return False
    return True

def solution(nums):
    cnt = 0
    for a, b, c in combinations(nums, 3):
        if is_prime(a + b + c):
            cnt += 1
    return cnt

print(solution([1,2,3,4]))
print(solution([1,2,7,6,4]))