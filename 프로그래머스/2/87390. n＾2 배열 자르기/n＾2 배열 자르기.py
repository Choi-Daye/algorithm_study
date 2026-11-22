def solution(n, left, right):
    answer = []
    
    first_row, first_col = left//n, left%n
    last_row, last_col = right//n, right%n
    
    for i in range(first_row, last_row+1):
        for j in range(n):
            if i == first_row and j < first_col:
                continue
            else:
                if i > j:
                    answer.append(i+1)
                    if i == last_row and j == last_col:
                        break
                else:
                    answer.append(j+1)
                    if i == last_row and j == last_col:
                        break
    return answer