# 자주 나오는 수학 도구

# 소수판별
def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:   # i가 √n 이하인 동안
        if n % i == 0:
            return False
        i += 1
    return True

print(is_prime(7))

# 에라토스테네스의 체
def primes_up_to(n):
    answer = []
    is_p = [True] * (n+1)
    is_p[0], is_p[1] = False, False

    i = 2
    while i * i <= n:
        if is_p[i]:
            for j in range(i*i, n+1, i):
                is_p[j] = False
        i += 1

    for idx, val in enumerate(is_p):
        if val:
            answer.append(idx)
    return answer

print(primes_up_to(30))

# 약수
def divisor(n):
    result = []
    i = 1
    while i * i <= n:
        if n % i == 0:
            result.append(i)
            if i * i != n:
                result.append(n // i)
        i += 1
    return sorted(result)

print(divisor(12))

# 최대공약수와 최소공배수
def my_gcd(a, b):
    while b:
        a, b = b, a % b
    return a

from math import gcd, lcm
print(f"gcd = {gcd(12, 18)}, lcm = {lcm(12, 18)}")
print(f"lcm = {12*18 // gcd(12, 18)} ")