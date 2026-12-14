# 예제: 세 수를 골라 합이 소수인 경우 세기
# 1. 무엇을 시도 -> 3개 고르기(순서 상관 없음) -> 조합
# 2. 경우의 수? -> 숫자가 최대 50개면 50C3 = 19600 -> 충분히 가능
# 3. 확인 -> 합이 소수인지
from itertools import combinations

def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True

def solution(nums):
    cnt = 0
    for a, b, c in combinations(nums, 3):
        if is_prime(a + b + c):
            cnt += 1
    return cnt

print(solution([1, 2, 3, 4]))