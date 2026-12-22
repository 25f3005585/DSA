class Solution:
    def recursion(self, nums, index, n, dp):
        if index >= n:
            dp[index] = 0
            return dp[index]

        if dp[index] != -1:
            return dp[index]

        rob = nums[index] + self.recursion(nums, index + 2, n, dp)
        skip = self.recursion(nums, index + 1, n, dp)

        dp[index] = max(rob, skip)

        return dp[index]

    def rob(self, nums: list[int]) -> int:
        n = len(nums)

        if n == 1:
            return nums[0]

        if n == 2:
            return max(nums[0], nums[1])

        dp = [-1] * (n + 2)

        return self.recursion(nums, 0, n, dp)
