class Solution:
    def recursion(self, row, col, m, n, grid, dp):
        if row > m or col > n:
            return float("inf")

        if row == m and col == n:
            dp[row][col] = grid[row][col]
            return dp[row][col]

        if dp[row][col] != -1:
            return dp[row][col]

        sum1 = self.recursion(row + 1, col, m, n, grid, dp)
        sum2 = self.recursion(row, col + 1, m, n, grid, dp)

        dp[row][col] = grid[row][col] + min(sum1, sum2)

        return dp[row][col]

    def minPathSum(self, grid: list[list[int]]) -> int:

        m = len(grid)
        n = len(grid[0])

        dp = [[-1 for _ in range(n)] for _ in range(m)]

        return self.recursion(0, 0, m - 1, n - 1, grid, dp)
