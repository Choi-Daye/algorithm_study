def solution(arr1, arr2):
    trans_arr2 = list(zip(*arr2))
    answer = []
    
    for row in arr1:
        new_row = []
        for col in trans_arr2:
            num = 0
            for x, y in zip(row, col):
                num += x * y
            new_row.append(num)
        answer.append(new_row)
    
    return answer