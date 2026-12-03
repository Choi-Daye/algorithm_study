def solution(topping):
    cnt = 0
    a, b = {}, {}
    
    for t in topping:
        if t in a:
            a[t] += 1
        else:
            a[t] = 1
    
    for i in range(len(topping)):
        if topping[i] in b:
            b[topping[i]] += 1
        else:
            b[topping[i]] = 1
            
        a[topping[i]] -= 1
        if a[topping[i]] == 0:
            a.pop(topping[i])
        
        if len(a) == len(b):
            cnt += 1
    return cnt