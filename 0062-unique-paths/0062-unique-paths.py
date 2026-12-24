class Solution:
    # def recursion(self, row, col, desRow, desCol, dp):
    #     if row == desRow and col == desCol:
    #         dp[row][col] = 1
    #         return dp[row][col]

    #     if row > desRow or col > desCol:
    #         return 0

    #     if dp[row][col] != -1:
    #         return dp[row][col]

    #     dp[row][col] = self.recursion(row + 1, col, desRow, desCol, dp) + self.recursion(
    #         row, col + 1, desRow, desCol, dp
    #     )
    #     return dp[row][col]

    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[-1 for _ in range(n)] for _ in range(m)]

        for i in range(m):
            dp[i][n-1] = 1
        
        for i in range(n):
            dp[m-1][i] = 1

        for i in range(m-2, -1 , -1):
            for j in range(n-2, -1, -1):
                dp[i][j] = dp[i+1][j] + dp[i][j+1]
        
        return dp[0][0]