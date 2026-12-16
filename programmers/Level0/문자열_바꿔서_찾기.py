def solution(myString, pat):
    answer = []
    for ch in myString:
        answer.append("B" if ch == "A" else "A")
    return int(pat in "".join(answer))

def solution2(myString, pat):
    table = str.maketrans("AB", "BA")
    return int(pat in myString.translate(table))

print(solution2("ABBAA", "AABB"))
print(solution2("ABAB", "ABAB"))