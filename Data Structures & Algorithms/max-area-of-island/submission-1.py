class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0

        m, n = len(grid), len(grid[0])
        largest = 0
        
        def dfs(grid, i, j):
            nonlocal m, n

            if i >= m or i < 0 or j >= n or j < 0 or grid[i][j] == 0:
                return 0
            
            grid[i][j] = 0

            return dfs(grid, i, j-1) + dfs(grid, i, j+1) + dfs(grid, i-1, j) + dfs(grid, i+1, j) + 1
        
        for i in range(m):
            for j in range(n):
                
                if grid[i][j] == 1:
                    curr = dfs(grid, i, j)
                    largest = max(curr, largest)
                
                continue

        return largest
        