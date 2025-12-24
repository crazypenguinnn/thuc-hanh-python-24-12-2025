def solution_ex2(watering_can, N,M):
    garden= [[0]*N for _ in range(N)]
    for may in watering_can:
        r , c, power= may[0], may[1], may[2]
        garden[r][c] = 1
        for i in range(1,power + 1):
            if r - i >= 0: garden[r - i][c] = 1
            if r + i < N:  garden[r + i][c] = 1
            if c - i >= 0: garden[r][c - i] = 1
            if c + i < N:  garden[r][c + i] = 1
    count = 0
    for i in range(N):
        for j in range(N):
            if garden[i][j]==0:
                count+=1
    return count
print(solution_ex2([[2,2,2],[0,0,1]],5,2))