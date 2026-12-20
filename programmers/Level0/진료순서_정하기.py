def solution(emergency):
    answer = []
    sorted_list = sorted(emergency, reverse=True)
    for e in emergency:
        answer.append(sorted_list.index(e)+1)
    return answer

print(solution([3, 76, 24]))
print(solution([1, 2, 3, 4, 5, 6, 7]))
print(solution([30, 10, 23, 6, 100]))