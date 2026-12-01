def solution(arr1, arr2):    
    answer = [[0]*len(arr2[0]) for _ in range(len(arr1))]
    n, m = len(arr2), len(arr2[0])
    trans_arr2 = []
    
    for i in range(m):
        l = []
        for j in range(n):
            l.append(arr2[j][i])
        trans_arr2.append(l)
        
    print(trans_arr2)
        
    for a1_i, a1 in enumerate(arr1):
        for a2_i, a2 in enumerate(trans_arr2):
            num = 0
            for i in range(len(a1)):
                 num += a1[i] * a2[i]
            answer[a1_i][a2_i] = num
    
    return answer