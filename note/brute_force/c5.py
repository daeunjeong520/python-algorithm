# C5. 카드로 만들 수 있는 수
# 카드 N장 중에 K 장을 골라 순서대로 나열해서 만들 수 있는 서로 다른 수 개수 출력(순열, 중복제거)
import sys
from itertools import permutations

input = sys.stdin.readline
n, k = map(int, input().split())
cards = list(map(int, input().split()))

numbers = set()
for p in permutations(cards, k):
    numbers.add("".join(map(str, p)))
print(len(numbers))