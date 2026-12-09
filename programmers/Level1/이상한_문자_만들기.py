def solution(s):
    answer = []
    s = s.split(" ")
    for word in s:
        w = []
        for idx, ch in enumerate(word):
            w.append(ch.upper() if idx % 2 == 0 else ch.lower())
        answer.append("".join(w))

    return " ".join(answer)


def solution2(s):
    answer = []
    idx = 0

    for ch in s:
        if ch == " ":
            answer.append(ch)
            idx = 0
        else:
            answer.append(ch.upper() if idx % 2 == 0 else ch.lower())
            idx += 1

    return "".join(answer)

print(solution("try hello  world"))
print(solution2("try hello  world"))