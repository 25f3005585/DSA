class Solution:
    def recur(self, dp, n):
        if n <= 1:
            dp[n] = n
            return n

        if dp[n] != -1:
            return dp[n]

        first = self.recur(dp, n - 1)
        second = self.recur(dp, n - 2)
        dp[n] = first + second
        return dp[n]

    def fib(self, n: int) -> int:
        dp = [-1] * (n + 1)
        dp[n] = self.recur(dp, n)
        return dp[n]
