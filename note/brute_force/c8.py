# C8. 던전 탐험
# 최대 몇개의 던전을 탐험할 수 있는지
from itertools import permutations

def count_dungeons(k, case):
    cnt = 0
    for min_hp, consume_hp in case:
        if k < min_hp:
            return cnt
        k -= consume_hp
        cnt += 1
    return cnt

def solution(k, dungeons):
    return max(count_dungeons(k, case) for case in permutations(dungeons))

print(solution(80, [[80, 20], [50, 40], [30, 10]]))