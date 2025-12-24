def solution_bai3(N, M, area, C):
    grid = [[0] * N for _ in range(N)]

    for hinh in area:
        r1, c1, r2, c2, mau_can_to = hinh
        for i in range(r1, r2 + 1):
            for j in range(c1, c2 + 1):
                current_color = grid[i][j]
                if current_color == 3:
                    continue
                if current_color == 0:
                    grid[i][j] = mau_can_to
                elif current_color != mau_can_to:
                    grid[i][j] = 3
    count = 0
    for i in range(N):
        for j in range(N):
            if grid[i][j] == C:
                count += 1
                
    return count
print(solution_bai3(10,2,[[1,1,5,4,1],[2,3,6,6,2]],3))