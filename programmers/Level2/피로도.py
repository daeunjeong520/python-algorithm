from itertools import permutations

def solution(k, dungeons):
    max_cnt = 0
    for d in permutations(dungeons):
        cnt = 0
        current_hp = k
        for min_hp, consume_hp in d:
            if current_hp < min_hp:
                break
            cnt += 1
            current_hp -= consume_hp
        max_cnt = max(max_cnt, cnt)
    return max_cnt

print(solution(80, [[80,20],[50,40],[30,10]]))