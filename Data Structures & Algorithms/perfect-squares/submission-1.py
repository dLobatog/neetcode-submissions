
from functools import cache
class Solution:
    def numSquares(self, n: int) -> int:
        dp = [n] * (n + 1)
        dp[n] = 0

        
        # if i == n:
        #     return 0
        for i in range(n-1, -1, -1):    
            j = 1

            while i + j ** 2 <= n:
                dp[i] = min(dp[i], dp[i + j**2] + 1)
                j += 1

        return dp[0]