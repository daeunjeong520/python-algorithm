from collections import Counter

def solution(strArr):
    c = Counter(map(len, strArr))
    return c.most_common(1)[0][1]

def solution2(strArr):
    cnt = [0]*31
    for word in strArr:
        cnt[len(word)] += 1
    return max(cnt)

print(solution2(["a","bc","d","efg","hi"]))