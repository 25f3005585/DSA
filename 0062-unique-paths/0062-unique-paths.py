class Solution:
    def recursion(self, row, col, desRow, desCol, dp):
        if row == desRow and col == desCol:
            dp[row][col] = 1
            return dp[row][col]

        if row > desRow or col > desCol:
            return 0

        if dp[row][col] != -1:
            return dp[row][col]

        dp[row][col] = self.recursion(row + 1, col, desRow, desCol, dp) + self.recursion(
            row, col + 1, desRow, desCol, dp
        )
        return dp[row][col]

    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[-1 for _ in range(n)] for _ in range(m)]
        return self.recursion(0, 0, m - 1, n - 1, dp)
