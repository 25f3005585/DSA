class Solution:
    # def uniquePaths(self, m: int, n: int) -> int:
    #     dp = [[-1 for _ in range(n)] for _ in range(m)]

    #     for i in range(m):
    #         dp[i][n - 1] = 1

    #     for i in range(n):
    #         dp[m - 1][i] = 1

    #     for i in range(m - 2, -1, -1):
    #         for j in range(n - 2, -1, -1):
    #             dp[i][j] = dp[i + 1][j] + dp[i][j + 1]

    #     return dp[0][0]

    def recursion(self, row, col, desRow, desCol, obstacleGrid, dp):
        if row > desRow or col > desCol:
            return 0

        if obstacleGrid[row][col] == 1:
            return 0

        if row == desRow and col == desCol:
            dp[row][col] = 1
            return dp[row][col]

        if dp[row][col] != -1:
            return dp[row][col]

        dp[row][col] = self.recursion(
            row + 1, col, desRow, desCol, obstacleGrid, dp
        ) + self.recursion(row, col + 1, desRow, desCol, obstacleGrid, dp)
        return dp[row][col]

    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        m = len(obstacleGrid)
        n = len(obstacleGrid[0])

        dp = [[-1 for _ in range(n)] for _ in range(m)]

        return self.recursion(0, 0, m - 1, n - 1, obstacleGrid, dp)
