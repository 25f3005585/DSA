class Solution:
    def recursion(self, row, col, m, n, grid, dp):
        if row > m or col > n:
            return float("inf")

        if row == m and col == n:
            return max(1, 1 - grid[row][col])

        if dp[row][col] is not None:
            return dp[row][col]

        down = self.recursion(row + 1, col, m, n, grid, dp)
        right = self.recursion(row, col + 1, m, n, grid, dp)

        dp[row][col] = max(1, min(down, right) - grid[row][col])

        return dp[row][col]

    def calculateMinimumHP(self, dungeon: list[list[int]]) -> int:
        m = len(dungeon)
        n = len(dungeon[0])

        dp = [[None for _ in range(n)] for _ in range(m)]

        return self.recursion(0, 0, m - 1, n - 1, dungeon, dp)