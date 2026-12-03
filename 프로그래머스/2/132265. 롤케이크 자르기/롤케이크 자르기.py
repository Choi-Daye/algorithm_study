from collections import Counter

def solution(topping):
    cnt = 0
    left, right = Counter(), Counter(topping)
    
    for i in range(len(topping) - 1):
        t = topping[i]
        left[t] += 1
        right[t] -= 1
        if right[t] == 0:
            del right[t]
        
        if len(right) == len(left):
            cnt += 1
    return cnt