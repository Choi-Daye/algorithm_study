def solution(k, dungeons):
    n = len(dungeons)
    visited = [False] * n
    max_count = 0
    
    def dfs(current_k, count):
        nonlocal max_count
        
        if count > max_count:
            max_count = count

        for i in range(n):
            min_fatigue, use_fatigue = dungeons[i]
            
            if not visited[i] and current_k >= min_fatigue:
                visited[i] = True    
                dfs(current_k - use_fatigue, count + 1)

                visited[i] = False
                
    dfs(k, 0)
    return max_count