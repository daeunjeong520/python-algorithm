def solution(sizes):
    max_w = max_h = 0
    for w, h in sizes:
        if h > w:
            w, h = h, w
        max_w = max(max_w, w)
        max_h = max(max_h, h)
    return max_w * max_h

# 긴변 중 최대 * 짧은 변 중 최대
# max(60, 70, 60, 80) * min(50, 30, 30, 40)
def solution2(sizes):
    return max(max(s) for s in sizes) * max(min(s) for s in sizes)

print(solution2([[60, 50], [30, 70], [60, 30], [80, 40]]))
print(solution2([[10, 7], [12, 3], [8, 15], [14, 7], [5, 15]]))
print(solution2([[14, 4], [19, 6], [6, 16], [18, 7], [7, 11]]))