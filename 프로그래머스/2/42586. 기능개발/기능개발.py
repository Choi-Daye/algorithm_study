def solution(progresses, speeds):
    days = [(100-p +s-1)//s for p, s in zip(progresses, speeds)]
    
    answer = []
    release = days[0]
    cnt = 0
    
    for d in days:
        if d <= release:
            cnt += 1
        else:
            answer.append(cnt)
            release = d
            cnt = 1
    
    answer.append(cnt)
    return answer