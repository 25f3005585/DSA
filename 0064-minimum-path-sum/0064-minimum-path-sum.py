class Solution:
    # def recursion(self, row, col, m, n, grid, dp):
    #     if row > m or col > n:
    #         return float("inf")

    #     if row == m and col == n:
    #         dp[row][col] = grid[row][col]
    #         return dp[row][col]

    #     if dp[row][col] != -1:
    #         return dp[row][col]

    #     sum1 = self.recursion(row + 1, col, m, n, grid, dp)
    #     sum2 = self.recursion(row, col + 1, m, n, grid, dp)

    #     dp[row][col] = grid[row][col] + min(sum1, sum2)

    #     return dp[row][col]

    def minPathSum(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        dp = [[-1 for _ in range(n)] for _ in range(m)]
        dp[m - 1][n - 1] = grid[m - 1][n - 1]

        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                if i == m - 1 and j == n - 1:
                    continue

                down = dp[i + 1][j] if i + 1 < m else float("inf")
                right = dp[i][j + 1] if j + 1 < n else float("inf")

                dp[i][j] = grid[i][j] + min(down, right)

        return dp[0][0]
