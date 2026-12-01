class Solution:
    # memorization - top to down
    # def recur(self, dp, n):
    #     if n <= 1:
    #         dp[n] = n
    #         return n

    #     if dp[n] != -1:
    #         return dp[n]

    #     first = self.recur(dp, n - 1)
    #     second = self.recur(dp, n - 2)
    #     dp[n] = first + second
    #     return dp[n]

    # def fib(self, n: int) -> int:
    #     dp = [-1] * (n + 1)
    #     dp[n] = self.recur(dp, n)
    #     return dp[n]

    # Tabulation - bottom to top
    # def fib(self, n: int) -> int:
    #     if n <= 1:
    #         return n

    #     dp = [-1] * (n + 1)

    #     dp[0] = 0
    #     dp[1] = 1

    #     for i in range(2, n + 1):
    #         dp[i] = dp[i - 1] + dp[i - 2]

    #     return dp[n]

    # space optimized approach
    def fib(self, n: int) -> int:
        if n <= 1:
            return n

        prev2 = 0
        prev = 1

        for i in range(2, n + 1):
            ans = prev + prev2
            prev2 = prev
            prev = ans

        return prev