class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        if not grid:
            return 0

        # m/i, n/j = rows, columns
        m, n = len(grid), len(grid[0])

        res = 0
        
        def dfs(grid, i, j):
            nonlocal m, n

            if i >= m or i < 0:
                return
            
            if j >= n or j < 0:
                return

            if grid[i][j] == "0":
                return
            
            grid[i][j] = "0"

            dfs(grid, i, j-1) #go left
            dfs(grid, i, j+1) #go right
            dfs(grid, i-1, j) #go up
            dfs(grid, i+1, j) #go down
        
        for i in range(m):
            for j in range(n):
                
                if grid[i][j] == "1":
                    res += 1
                    dfs(grid, i, j)
                
                continue

        return res


        
        