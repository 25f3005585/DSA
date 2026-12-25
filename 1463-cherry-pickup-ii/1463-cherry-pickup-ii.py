class Solution:
    # def recursion(self, grid, i, j1, j2, m , n, dp):
    #     if j1 < 0 or j1 > n or j2 < 0 or j2 > n:
    #         return float("-inf")

    #     if i == m:
    #         if j1 == j2:
    #             dp[i][j1][j2] = grid[i][j1]
    #             return dp[i][j1][j2]
    #         else:
    #             dp[i][j1][j2] = grid[i][j1] + grid[i][j2]
    #             return dp[i][j1][j2]

    #     if dp[i][j1][j2] != -1:
    #         return dp[i][j1][j2]

    #     arr = [-1, 0, 1]

    #     dp[i][j1][j2] = float("-inf")

    #     for num1 in arr:
    #         for num2 in arr:
    #             value = 0
    #             if j1 == j2:
    #                 value = grid[i][j1]
    #             else:
    #                 value = grid[i][j1] + grid[i][j2]
    #             value += self.recursion(grid, i+1, j1+num1, j2+num2, m , n, dp)
    #             dp[i][j1][j2] = max(dp[i][j1][j2], value)

    #     return dp[i][j1][j2]

    def cherryPickup(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        arr = [-1, 0, 1]

        dp = [[[-1 for _ in range(n)] for _ in range(n)] for _ in range(m)]

        for j1 in range(n):
            for j2 in range(n):
                if j1 == j2:
                    dp[m - 1][j1][j2] = grid[m - 1][j2]
                else:
                    dp[m - 1][j1][j2] = grid[m - 1][j1] + grid[m - 1][j2]

        for i in range(m - 2, -1, -1):
            for j1 in range(n):
                for j2 in range(n):
                    maximum = float("-inf")
                    for num1 in arr:
                        for num2 in arr:
                            value = 0
                            if j1 == j2:
                                value = grid[i][j1]
                            else:
                                value = grid[i][j1] + grid[i][j2]

                            if 0 <= j1 + num1 < n and 0 <= j2 + num2 < n:
                                value += dp[i + 1][j1 + num1][j2 + num2]
                            else:
                                value = float("-inf")
                            maximum = max(maximum, value)
                    dp[i][j1][j2] = maximum

        return dp[0][0][n - 1]
