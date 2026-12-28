class Solution:
    # def recursion(self, nums, index, target, total_sum, n, dp, offset):
    #     if index == n:
    #         if total_sum == target:
    #             return 1
    #         else:
    #             return 0

    #     col = total_sum + offset

    #     if dp[index][col] != -1:
    #         return dp[index][col]

    #     dp[index][col] = self.recursion(
    #         nums, index + 1, target, total_sum + nums[index], n, dp, offset
    #     ) + self.recursion(
    #         nums, index + 1, target, total_sum - nums[index], n, dp, offset
    #     )

    #     return dp[index][col]

    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        n = len(nums)
        offset = sum(nums)

        if abs(target) > offset:
            return 0

        dp = [[0] * (2 * offset + 1) for _ in range(n + 1)]

        dp[n][target + offset] = 1

        for index in range(n - 1, -1, -1):
            for total_sum in range(-offset, offset + 1):

                add = total_sum + nums[index]
                subtract = total_sum - nums[index]

                if -offset <= add <= offset:
                    dp[index][total_sum + offset] += dp[index + 1][add + offset]

                if -offset <= subtract <= offset:
                    dp[index][total_sum + offset] += dp[index + 1][subtract + offset]

        return dp[0][offset]
