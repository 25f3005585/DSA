class Solution:
    # def recursion(self, triangle, row, col, dp):
    #     if row == len(triangle) - 1:
    #         return triangle[row][col]

    #     if dp[row][col] is not None:
    #         return dp[row][col]

    #     left = triangle[row][col] + self.recursion(
    #         triangle, row + 1, col, dp
    #     )

    #     right = triangle[row][col] + self.recursion(
    #         triangle, row + 1, col + 1, dp
    #     )

    #     dp[row][col] = min(left, right)
    #     return dp[row][col]

    def minimumTotal(self, triangle):
        n = len(triangle)
        dp = [[None] * len(row) for row in triangle]

        for j in range(n):
            dp[n-1][j] = triangle[n-1][j]
        
        for i in range(n-2, -1, -1):
            for j in range(len(triangle[i])):
                sum1 = triangle[i][j] + dp[i+1][j]
                sum2 = triangle[i][j] + dp[i+1][j+1]
                dp[i][j] = min(sum1, sum2)

        return dp[0][0]