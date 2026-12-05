class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        l, r = 0, 0
        res = 0

        for i in range(n):

            # even length
            l, r = i, i+1
            while l >= 0 and r < n and s[l] == s[r]:
                l -= 1
                r += 1
                res += 1
                
            # odd length
            l, r = i, i
            while l >= 0 and r < n and s[l] == s[r]:
                l -= 1
                r += 1
                res += 1
        
        return res

        
        