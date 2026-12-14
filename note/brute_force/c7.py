# C7. 부분집합의 합
# N개의 정수와 S가 주어짐. 크기가 1 이상인 부분집합 중에서 원소의 합이 S인 것의 개수 출력
import sys
from itertools import combinations

input = sys.stdin.readline
n, s = map(int, input().split())
nums = list(map(int, input().split()))
cnt = 0
for i in range(1, len(nums)+1):
    for subset in combinations(nums, i):
        if sum(subset) == s:
            cnt += 1

print(cnt)