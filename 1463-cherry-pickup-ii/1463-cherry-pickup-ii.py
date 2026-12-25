class Solution:
    def recursion(self, grid, i, j1, j2, m , n, dp):
        if j1 < 0 or j1 > n or j2 < 0 or j2 > n:
            return float("-inf")

        if i == m:
            if j1 == j2:
                dp[i][j1][j2] = grid[i][j1]
                return dp[i][j1][j2]
            else:
                dp[i][j1][j2] = grid[i][j1] + grid[i][j2]
                return dp[i][j1][j2]
        
        if dp[i][j1][j2] != -1:
            return dp[i][j1][j2]
        
        arr = [-1, 0, 1]

        dp[i][j1][j2] = float("-inf")

        for num1 in arr:
            for num2 in arr:
                value = 0
                if j1 == j2:
                    value = grid[i][j1]
                else:
                    value = grid[i][j1] + grid[i][j2]
                value += self.recursion(grid, i+1, j1+num1, j2+num2, m , n, dp)
                dp[i][j1][j2] = max(dp[i][j1][j2], value)
        
        return dp[i][j1][j2]


    def cherryPickup(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        dp = [[[-1 for _ in range(n)] for _ in range(n)] for _ in range(m)]

        return self.recursion(grid, 0, 0, n-1, m-1, n-1, dp)