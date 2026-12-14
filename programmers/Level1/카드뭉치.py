from collections import deque

def solution(cards1, cards2, goal):
    cards1, cards2 = deque(cards1), deque(cards2)
    for word in goal:
        if cards1 and cards1[0] == word:
            cards1.popleft()
        elif cards2 and cards2[0] == word:
            cards2.popleft()
        else:
            return "No"
    return "Yes"

# 인덱스로 풀기
# 카드를 실제로 빼는 대신, 지금 몇번째 카드 차례인지 기억하기
def solution2(cards1, cards2, goal):
    i = j = 0
    for word in goal:
        if i < len(cards1) and cards1[i] == word:
            i += 1
        elif j < len(cards2) and cards2[j] == word:
            j += 1
        else:
            return "No"
    return "Yes"

print(solution2(["i", "drink", "water"], ["want", "to"], ["i", "want", "to", "drink", "water"]))
print(solution2(["i", "water", "drink"], ["want", "to"], ["i", "want", "to", "drink", "water"]))