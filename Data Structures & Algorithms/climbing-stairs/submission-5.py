# DP Solution (Space optimized)
# instead of storing all ways at each level, we just update 2 variables

class Solution:
    def climbStairs(self, n: int) -> int:
        one, two = 1, 1 #two isn't relevant until we get to level 2 since fibonacci sequence hasn't started (no previous value yet technically)

        # since we already set step 1, we iterate n-1 steps
        # first iteration -> step 2 (and therefore starting the sequence / setting previous)
        for _ in range(n - 1):
            temp = one
            one = one + two
            two = temp

        return one

        