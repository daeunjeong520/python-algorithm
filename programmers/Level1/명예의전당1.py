def solution(k, score):
    answer, top = [], []
    for s in score:
        top.append(s)
        if len(top) > k:
            top.remove(min(top))
        answer.append(min(top))
    return answer

print(solution(3, [10, 100, 20, 150, 1, 100, 200]))
print(solution(4, [0, 300, 40, 300, 20, 70, 150, 50, 500, 1000]))