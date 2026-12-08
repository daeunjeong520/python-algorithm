def solution(arr):
    arr.remove(min(arr))
    return arr if arr else [-1]

print(solution([4,3,2,1]))
print(solution([10]))

# min(arr): O(n)
# 리스트를 처음부터 끝까지 훑어서 최솟값 찾음

# arr.remove(x): O(n)
# x를 찾을때까지 훑고 지운뒤 한칸씩 앞당김
# (찾기+당기기 합쳐서 리스트 한번 훑는 셈)

# 전체: O(n)+O(n)=O(n)