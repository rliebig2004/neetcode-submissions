class Solution:
    def solve(self, board: List[List[str]]) -> None:

        # replace ONLY surrounded regions
        # conditions for surrounded regions: enclosed in X cells
        # value replace: O -> X

        # keep track of failed cells around the border
        # recursively track failed regions connected to those failed cells around the border
        # remaining -> all valid regions
        # use regular traversal in each cell and to change the reamining valid cells.values to X

        invalid = set()
        m, n = len(board), len(board[0])

        def dfs(i, j):
            
            if ((i, j) in invalid or
                (i < 0 or i == m or j < 0 or j == n) or
                board[i][j] == 'X'):
                return
            
            invalid.add((i, j))
            dfs(i+1, j)
            dfs(i-1, j)
            dfs(i, j+1)
            dfs(i, j-1)
        
        for c in range(n):
            dfs(0, c)
            dfs(m-1, c)

        for r in range(m):
            dfs(r, 0)
            dfs(r, n-1)
        
        for i in range(m):
            for j in range(n):
                if ((i, j) in invalid) or (board[i][j] == 'X'):
                    continue
                board[i][j] = 'X'
                


        



        
        