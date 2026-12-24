class Solution:
    def recursion(self, matrix, row, col, n, dp):
        if row > n - 1 or col > n - 1 or row < 0 or col < 0:
            return float("inf")

        if row == n - 1:
            dp[row][col] = matrix[row][col]
            return dp[row][col]

        if dp[row][col] is not None:
            return dp[row][col]

        call1 = matrix[row][col] + self.recursion(matrix, row + 1, col - 1, n, dp)
        call2 = matrix[row][col] + self.recursion(matrix, row + 1, col, n, dp)
        call3 = matrix[row][col] + self.recursion(matrix, row + 1, col + 1, n, dp)

        dp[row][col] = min(call1, min(call2, call3))

        return dp[row][col]

    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        n = len(matrix)
        dp = [[None for _ in range(n)] for _ in range(n)]

        min_sum = float("inf")

        for i in range(n):
            sum_call = self.recursion(matrix, 0, i, n, dp)
            min_sum = min(min_sum, sum_call)

        return min_sum
