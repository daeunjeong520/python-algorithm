# C1.세수의 합
# 서로 다른 3개를 골라 합이 K가 되는 경우의 수 출력(조합)
import sys
from itertools import combinations
input = sys.stdin.readline

n, k = map(int, input().split())
nums = list(map(int, input().split()))
cnt = 0
for a, b, c in combinations(nums, 3):
    if a + b + c == k:
        cnt += 1
print(cnt)

# print(sum(1 for c in combinations(nums, 3) if sum(c) == k))