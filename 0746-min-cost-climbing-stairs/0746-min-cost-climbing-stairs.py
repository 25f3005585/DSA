class Solution:
    # def recursion(self, cost, index, n, dp):
    #     if index >= n:
    #         dp[index] = 0
    #         return 0

    #     if dp[index] != -1:
    #         return dp[index]

    #     a = self.recursion(cost, index + 1, n, dp)
    #     b = self.recursion(cost, index + 2, n, dp)
    #     dp[index] = cost[index] + min(a, b)

    #     return dp[index]

    # def minCostClimbingStairs(self, cost: list[int]) -> int:
    #     n = len(cost)

    #     dp = [-1] * (n + 2)

    #     cost_0 = self.recursion(cost, 0, n, dp)
    #     cost_1 = self.recursion(cost, 1, n, dp)

    #     cost = min(cost_0, cost_1)
    #     return cost

    # def minCostClimbingStairs(self, cost: list[int]) -> int:
    #     n = len(cost)
    #     dp = [-1] * (n + 2)
    #     dp[n + 1] = 0
    #     dp[n] = 0

    #     for i in range(n - 1, -1, -1):
    #         dp[i] = cost[i] + min(dp[i + 1],dp[i + 2])

    #     return min(dp[0], dp[1])

    def minCostClimbingStairs(self, cost: list[int]) -> int:
        n = len(cost)

        next_2 = 0
        next_1 = 0

        for i in range(n - 1, -1, -1):
            curr = cost[i] + min(next_2, next_1)
            next_2 = next_1
            next_1 = curr

        return min(next_1, next_2)
