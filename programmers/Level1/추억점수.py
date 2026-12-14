def solution(name, yearning, photo):
    answer = []
    d = dict(zip(name, yearning))
    for p in photo:
        total = sum(d.get(name, 0) for name in p)
        answer.append(total)
    return answer


print(solution(["may", "kein", "kain", "radi"], [5, 10, 1, 3], [["may", "kein", "kain", "radi"],["may", "kein", "brin", "deny"], ["kon", "kain", "may", "coni"]]))
print(solution(["kali", "mari", "don"], [11, 1, 55], [["kali", "mari", "don"], ["pony", "tom", "teddy"], ["con", "mona", "don"]]))