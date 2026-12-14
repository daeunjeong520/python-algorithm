# 완전탐색
# 가능한 경우를 하나도 빠짐없이 전부 시도해보는 방법
# 걸리는 시간 ~= 경우의 수 * 경우 하나를 확인하는데 드는 일
# python은 대략 1초에 1천만번~2천만번의 간단한 연산을 할 수 있음

# 방법1. 반복문으로 전부 시도하기
# 고를 개수가 2~3개로 정해져있으면 중첩 for문으로 충분함
# 조합: 5c3 = 10번 연산
nums = [1,2,3,4,5]
n = len(nums)
cnt = 0
for i in range(n):
    for j in range(i+1, n):
        for k in range(j+1, n):
            if nums[i] + nums[j] + nums[k] == 9:
                cnt += 1
print(cnt)

# 방법2. itertools로 경우 만들기
from itertools import combinations, permutations, product

data = [1, 2, 3]
print(list(combinations(data, 2)))    #3C2 (3)
print(list(permutations(data, 2)))    #3P2 (6)
print(list(product(data, repeat=2)))  #3^2 (9)