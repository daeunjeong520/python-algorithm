def solution(n_str):
    return str(int(n_str))

def solution2(n_str):
    return n_str.lstrip("0")

print(solution2("0010"))
print(solution2("854020"))