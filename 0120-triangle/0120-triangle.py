class Solution:
    def recursion(self, triangle, row, col, dp):
        if row == len(triangle) - 1:
            return triangle[row][col]

        if dp[row][col] is not None:
            return dp[row][col]

        left = triangle[row][col] + self.recursion(
            triangle, row + 1, col, dp
        )

        right = triangle[row][col] + self.recursion(
            triangle, row + 1, col + 1, dp
        )

        dp[row][col] = min(left, right)
        return dp[row][col]

    def minimumTotal(self, triangle):
        dp = [[None] * len(row) for row in triangle]
        return self.recursion(triangle, 0, 0, dp)