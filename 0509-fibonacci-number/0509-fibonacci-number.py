class Solution:
    def fib(self, n: int) -> int:
        dp = [-1] * (n + 1)

        def recursion(n):
            if n <= 1:
                dp[n] = n
                return dp[n]

            if dp[n] != -1:
                return dp[n]

            dp[n] = recursion(n - 1) + recursion(n - 2)
            return dp[n]

        dp[n] = recursion(n)
        return dp[n]
