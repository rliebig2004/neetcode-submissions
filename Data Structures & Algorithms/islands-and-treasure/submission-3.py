class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        m, n = len(grid), len(grid[0])
        cells = deque()
        distance = 1

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    cells.append((i,j))
        
        directions = [(-1,0), (0,1), (1,0), (0,-1)]
        while cells:
            cells_len = len(cells)

            for _ in range(cells_len):
                row, col = cells.popleft()
                
                for dr, dc in directions:
                    nr, nc = row + dr, col + dc
                    if m > nr >= 0 and n > nc >= 0:
                        if grid[nr][nc] > distance:
                            grid[nr][nc] = distance
                            cells.append((nr, nc))

            distance += 1

        



        