class Solution:
    def rob(self, nums: List[int]) -> int:
        # we need to consider start positions at idx 0 and idx 1
        # from current house -> we consider nearest non-adjacent house at i + 2, but also at i + 3, since i+2 and i+3 are adjacent but both are valid positions from i.

        if len(nums) == 1:
            return nums[0]

        n = len(nums)
        dp = [0] * n 
        dp[0] = nums[0]
        dp[1] = max(nums[0],nums[1])

        for i in range(2, n):
            dp[i] = max(dp[i-1], (nums[i] + dp[i-2]))

        return dp[n-1]


        