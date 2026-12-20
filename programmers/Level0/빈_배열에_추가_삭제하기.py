def solution(arr, flag):
    answer = []
    for n, f in zip(arr, flag):
        if f:
            answer += [n] * 2 * n
        else:
            del answer[-n:]
    return answer


print(solution([3, 2, 4, 1, 3], [True, False, True, False, False]))