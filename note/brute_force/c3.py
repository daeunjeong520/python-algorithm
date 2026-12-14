# C3. 모든 비밀번호
# 1부터 N까지 숫자로 만들수 있는 두자리 비밀번호 사전순으로 한줄에 하나씩 출력(중복순열)
import sys
from itertools import product
input = sys.stdin.readline

n = int(input())
for a, b in product(range(1, n+1), repeat=2):
    print(f"{a}{b}")