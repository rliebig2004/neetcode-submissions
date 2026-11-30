class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        # purpose: find all the cells that have at least 1 direction to pacific and 1 direction atlantic
        # traverse the heights -> start from the edges (i.e. valid coordinates) and recurse looking for valid coordinates
        # conditions: water can flow from a cell1 -> cell2 if cell2 <= cell1 (current)
        # the coordinates of the cell (i,j) is a valid pair -> appended to res

        # dfs

        # base cases:
        # out of bounds
        # the next cell < the current cell
        
        # keep track:
        # coordinates valid in pacific and atlantic (hashset)
        # separate dfs calls
        # validity of each direction -> bool
        # infinite recursion -> this wouldn't happen
        # return coordinates in each hashset

        res = [] #coordinates of valid cells

        if not heights:
            return res

        m, n = len(heights), len(heights[0])
        pacific, atlantic = set(), set()

        def dfs(i, j, visit, prevHeight):
            if ((i, j) in visit or
                (i < 0 or i == m) or
                (j < 0 or j == n) or
                prevHeight > heights[i][j]
            ):
                return
            
            visit.add((i,j))
            dfs(i+1, j, visit, heights[i][j])
            dfs(i-1, j, visit, heights[i][j])
            dfs(i, j+1, visit, heights[i][j])
            dfs(i, j-1, visit, heights[i][j])

        for c in range(n):
            dfs(0, c, pacific, heights[0][c])
            dfs(m-1, c, atlantic, heights[m-1][c])

        for r in range(m):
            dfs(r, 0, pacific, heights[r][0])
            dfs(r, n-1, atlantic, heights[r][n-1])

        for i in range(m):
            for j in range(n):
                if (i,j) in pacific and (i,j) in atlantic:
                    res.append([i, j])            

        return res

        