class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        rotten = deque()
        freshOranges, minutes = 0, 0

        # preMapping
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    rotten.append((i, j))
                if grid[i][j] == 1:
                    freshOranges += 1
        
        # start BFS
        directions = [(-1,0), (0,1), (1,0), (0,-1)]
        while rotten and freshOranges > 0:
            rotten_length = len(rotten)

            for _ in range(rotten_length):
                row, col = rotten.popleft()

                for dr, dc in directions:
                    nr, nc = row + dr, col + dc
                    if m > nr >= 0 and n > nc >= 0:
                        if grid[nr][nc] == 1:
                            grid[nr][nc] = 2
                            freshOranges -= 1
                            rotten.append((nr, nc))
                
            minutes += 1
        
        return minutes if freshOranges == 0 else -1
        
        