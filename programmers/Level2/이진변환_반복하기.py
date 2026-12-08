def solution(s):

    total_cnt, zero_cnt = 0, 0

    while s != "1":
        zero_cnt += s.count("0")
        s = s.replace("0", "")
        s = len(s)

        rst = []
        while s > 0:
            rst.append(s%2)
            s //= 2
        s = "".join(map(str, reversed(rst)))
        total_cnt += 1
    return [total_cnt, zero_cnt]


print(solution("0111010"))
print(solution("110010101001"))
print(solution("01110"))
print(solution("1111111"))