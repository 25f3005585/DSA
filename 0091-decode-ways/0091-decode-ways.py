class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        dp = [-1] * n

        def solve(i):
            if i == n:
                return 1

            if s[i] == '0':
                return 0

            if dp[i] != -1:
                return dp[i]

            dp[i] = solve(i + 1)

            if i + 1 < n and 10 <= int(s[i:i+2]) <= 26:
                dp[i] += solve(i + 2)

            return dp[i]

        return solve(0)