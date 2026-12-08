def solution(absolutes, signs):
    total = 0
    for n, s in zip(absolutes, signs):
        total = total+n if s else total-n
    return total


print(solution([4,7,12], [True, False, True]))
print(solution([1,2,3], [False, False, True]))