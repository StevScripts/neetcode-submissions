class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        q = deque()
        ROWS,COLS = len(grid), len(grid[-1])
        directions = [[1,0],[-1,0],[0,-1],[0,1]]
        curDistance = 1
        INF = 214783647

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    q.append([r,c])

        while q:
            for i in range(len(q)):
                row,col = q.popleft()

                for dr,dc in directions:
                    curRow,curCol = dr + row, dc + col

                    if curRow < 0 or curCol < 0 or curRow >= ROWS or curCol >= COLS or grid[curRow][curCol] <= curDistance:
                        continue

                    grid[curRow][curCol] = curDistance
                    q.append([curRow,curCol])

            curDistance += 1
                    


