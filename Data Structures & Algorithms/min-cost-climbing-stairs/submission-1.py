# DP Solution (Top-Down)
class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:

        # you pay first to go to the designated floor (idx)
        # top = len(cost)
        # floor = idx + 1 -> cost of that floor = idx 
        # -> floor1 = index 1 = cost[1]

        # logic: at each level -> get the minimum cost to get to current level

        cache = [-1] * len(cost)

        def dfs(i):
            if i >= len(cost):
                return 0
            
            if cache[i] != -1:
                return cache[i]
            
            cache[i] = cost[i] + min(dfs(i + 1), dfs(i + 2))
            return cache[i]

        return min(dfs(0), dfs(1))