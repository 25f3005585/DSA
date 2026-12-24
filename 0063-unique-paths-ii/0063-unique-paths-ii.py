class Solution:
    # def recursion(self, row, col, desRow, desCol, obstacleGrid, dp):
    #     if row > desRow or col > desCol:
    #         return 0

    #     if obstacleGrid[row][col] == 1:
    #         return 0

    #     if row == desRow and col == desCol:
    #         dp[row][col] = 1
    #         return dp[row][col]

    #     if dp[row][col] != -1:
    #         return dp[row][col]

    #     dp[row][col] = self.recursion(
    #         row + 1, col, desRow, desCol, obstacleGrid, dp
    #     ) + self.recursion(row, col + 1, desRow, desCol, obstacleGrid, dp)
    #     return dp[row][col]

    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        m = len(obstacleGrid)
        n = len(obstacleGrid[0])

        if obstacleGrid[m - 1][n - 1] == 1:
            return 0

        dp = [[-1 for _ in range(n)] for _ in range(m)]

        dp[m - 1][n - 1] = 1

        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):

                if obstacleGrid[i][j] == 1:
                    dp[i][j] = 0
                    continue

                if i == m - 1 and j == n - 1:
                    continue

                down = dp[i + 1][j] if i + 1 < m else 0
                right = dp[i][j + 1] if j + 1 < n else 0

                dp[i][j] = down + right

        return dp[0][0]
