class Solution:
    def rob(self, nums: List[int]) -> int:

        n = len(nums)
        if n == 1:
            return nums[0]
        return max(self.helper(nums[1:]),
                   self.helper(nums[:-1]))
        
    def helper(self, nums: List[int]) -> int:
        m = len(nums)
        if not nums:
            return 0
        if m == 1:
            return nums[0]
        
        nums[1] = max(nums[0], nums[1])

        for i in range(2, m):
            nums[i] = max(nums[i-1], nums[i] + nums[i-2])
        
        return nums[m-1]
        
        