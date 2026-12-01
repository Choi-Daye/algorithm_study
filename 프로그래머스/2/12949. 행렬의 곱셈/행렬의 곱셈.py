def solution(arr1, arr2):    
    n, m = len(arr2), len(arr2[0])
    trans_arr2, answer = [], []
    
    for i in range(m):
        l = []
        for j in range(n):
            l.append(arr2[j][i])
        trans_arr2.append(l)
        
    for a1 in arr1:
        row_res = []
        for a2 in trans_arr2:
            num = 0
            for i in range(len(a1)):
                 num += a1[i] * a2[i]
            row_res.append(num)
        answer.append(row_res)    
    return answer