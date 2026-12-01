class Solution:
    def recursion(self, nums, index, n, dp):
        if index >= n:
            return 0

        if dp[index] != -1:
            return dp[index]

        cost = nums[index]

        jump1 = self.recursion(nums, index + 1, n, dp)
        jump2 = self.recursion(nums, index + 2, n, dp)

        dp[index] = cost + min(jump1, jump2)
        return dp[index]

    def minCostClimbingStairs(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [-1] * n
        cost0 = self.recursion(nums, 0, n, dp)
        cost1 = self.recursion(nums, 1, n, dp)
        minCost = min(cost0, cost1)
        return minCost
