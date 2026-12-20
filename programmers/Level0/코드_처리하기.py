def solution(code):
    mode = 0
    ret = []
    for idx, c in enumerate(code):
        if c == "1":
            mode = 1 if mode == 0 else 0
        elif idx % 2 == mode:
            ret.append(c)
    return "".join(ret) or "EMPTY"

print(solution("abc1abc1abc"))