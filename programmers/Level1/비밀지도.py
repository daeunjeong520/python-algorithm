def to_binary(x, n):
    if x == 0:
        return "0"*n
    
    temp = []
    while x > 0:
        temp.append(str(x%2))
        x //= 2
    return f"{int(''.join(reversed(temp))):0{n}}"

def solution(n, arr1, arr2):
    answer = []

    for r in range(n):
        row = []
        r1 = to_binary(arr1[r], n)
        r2 = to_binary(arr2[r], n)

        for c1, c2 in zip(r1, r2):
            row.append(" " if c1 == c2 == "0" else "#")
        answer.append("".join(row))
    return answer

print(solution(5, [9, 20, 28, 18, 11], [30, 1, 21, 17, 28]))
print(solution(6, [46, 33, 33 ,22, 31, 50], [27 ,56, 19, 14, 14, 10]))