class Solution:
    # Recursion + memorization
    # def climbStairs(self, n: int) -> int:
    #     dp = [-1] * (n + 1)

    #     def recursion(n):
    #         if n <= 2:
    #             dp[n] = n
    #             return dp[n]

    #         if dp[n] != -1:
    #             return dp[n]

    #         dp[n] = recursion(n - 1) + recursion(n - 2)
    #         return dp[n]

    #     dp[n] = recursion(n)
    #     return dp[n]

    # Tabulation
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        dp = [-1] * (n + 1)
        dp[1] = 1
        dp[2] = 2

        for i in range(3, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]

        return dp[n]

    # space optimized
    # def climbStairs(self, n: int) -> int:
    #     if n <= 2:
    #         return n

    #     prev1 = 2
    #     prev2 = 1

    #     for i in range(3, n + 1):
    #         curr = prev1 + prev2
    #         prev2 = prev1
    #         prev1 = curr

    #     return prev1
