def solution(d, budget):
    cnt = 0
    d.sort()
    for price in d:
        if price > budget:
            break
        cnt += 1
        budget -= price
    return cnt

print(solution([1,3,2,5,4], 9))
print(solution([2,2,3,3], 10))