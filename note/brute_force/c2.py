# C2. 최대공약수와 최소공배수 (math.gcd 없이)
import sys
input = sys.stdin.readline

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

a, b = map(int, input().split())
g = gcd(a, b)
l = a * b // g
print(f"{g} {l}")