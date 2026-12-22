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

        dp1 = [-1] * (n + 1)
        dp2 = [-1] * (n + 1)

        arr1 = nums[1:]
        arr2 = nums[:n-1]

        return max(self.recursion(arr1, 0, n-1, dp1), self.recursion(arr2, 0, n-1, dp2))

    # def rob(self, nums: list[int]) -> int:
    #     n = len(nums)

    #     if n == 1:
    #         return nums[0]

    #     if n == 2:
    #         return max(nums[0], nums[1])

    #     dp = [-1] * (n + 2)
    #     dp[n+1] = 0
    #     dp[n] = 0

    #     for i in range(n-1, -1, -1):
    #         rob = nums[i] + dp[i+2]
    #         skip = dp[i+1]

    #         dp[i] = max(rob, skip)

    #     return dp[0]

    # def rob(self, nums: list[int]) -> int:
    #     n = len(nums)

    #     if n == 1:
    #         return nums[0]

    #     if n == 2:
    #         return max(nums[0], nums[1])
        
    #     next2 = 0
    #     next1 = 0

    #     for i in range(n-1, -1, -1):
    #         curr = max(nums[i] + next2, next1)
    #         next2 = next1
    #         next1 = curr

    #     return next1
        