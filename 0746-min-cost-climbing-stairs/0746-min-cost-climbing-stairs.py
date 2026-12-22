class Solution:
    def recursion(self, cost, index, n, dp):
        if index >= n:
            dp[index] = 0
            return 0
        
        if dp[index] != -1:
            return dp[index]

        a = self.recursion(cost, index + 1, n, dp)
        b = self.recursion(cost, index + 2, n, dp)
        dp[index] = cost[index] + min(a, b)

        return dp[index]

    def minCostClimbingStairs(self, cost: list[int]) -> int:
        n = len(cost)

        dp = [-1] * (n + 2)

        cost_0 = self.recursion(cost, 0, n, dp)
        cost_1 = self.recursion(cost, 1, n, dp)

        cost = min(cost_0, cost_1)
        return cost
