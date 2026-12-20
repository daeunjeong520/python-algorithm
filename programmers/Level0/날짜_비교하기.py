def solution(date1, date2):
    y1, m1, d1 = date1
    y2, m2, d2 = date2

    if y1 != y2:
        return 1 if y1 < y2 else 0
    elif m1 != m2:
        return 1 if m1 < m2 else 0
    else:
        return 1 if d1 < d2 else 0

# 리스트 비교: 사전식 비교(앞에서부터 하나씩 비교)
# 연 -> 월 -> 일 순으로 비교함
def solution2(date1, date2):
    return int(date1 < date2)

print(solution2([2021, 12, 28], [2021, 12, 29]))
print(solution2([1024, 10, 24], [1024, 10, 24]))