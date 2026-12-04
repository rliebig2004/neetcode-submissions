# DP Solution (Bottom-Up)
class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:

        # Let dp[i] represent the minimum cost to reach step i.
        # To reach step i, you can:

        # Come from step i-1, after spending dp[i-1] to get there, then pay cost[i-1]
        # Come from step i-2, after spending dp[i-2] to get there, then pay cost[i-2]

        n = len(cost)
        dp = [0] * (n+1)

        for i in range(2, n+1):
            dp[i] = min((dp[i-1] + cost[i-1]), dp[i-2] + cost[i-2])
        
        return dp[n]

            
        



            
        