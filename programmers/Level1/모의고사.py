def solution(answers):
    correct = {1:0, 2:0, 3:0}
    a = [1,2,3,4,5]
    b = [2,1,2,3,2,4,2,5]
    c = [3,3,1,1,2,2,4,4,5,5]

    for idx, ans in enumerate(answers):
        if ans == a[idx%len(a)]:
            correct[1] += 1
        if ans == b[idx%len(b)]:
            correct[2] += 1
        if ans == c[idx%len(c)]:
            correct[3] += 1

    mx = max(correct.values())
    return [k for k,v in correct.items() if v == mx]


print(solution([1,2,3,4,5]))
print(solution([1,3,2,4,2]))