class Solution:
    def recursion(self, nums, index, target, total_sum, n, dp, offset):
        if index == n:
            if total_sum == target:
                return 1
            else:
                return 0

        col = total_sum + offset

        if dp[index][col] != -1:
            return dp[index][col]

        dp[index][col] = self.recursion(
            nums, index + 1, target, total_sum + nums[index], n, dp, offset
        ) + self.recursion(
            nums, index + 1, target, total_sum - nums[index], n, dp, offset
        )

        return dp[index][col]

    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        n = len(nums)
        offset = sum(nums)

        dp = [[-1] * (2 * offset + 1) for _ in range(n)]
        return self.recursion(nums, 0, target, 0, n, dp, offset)
