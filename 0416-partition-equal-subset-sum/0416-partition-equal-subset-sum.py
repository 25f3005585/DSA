class Solution:
    def recursion(self, index, arr, target, n, dp):
        if target == 0:
            return True

        if index == n - 1:
            return arr[index] == target

        if dp[index][target] != -1:
            return dp[index][target]

        take = False

        if target >= arr[index]:
            take = self.recursion(index + 1, arr, target - arr[index], n, dp)

        not_take = self.recursion(index + 1, arr, target, n, dp)

        dp[index][target] = take or not_take

        return dp[index][target]

    def isSubsetSum(self, arr: list[int], target: int) -> bool:
        n = len(arr)
        dp = [[-1] * (target + 1) for _ in range(n)]

        return self.recursion(0, arr, target, n, dp)

    def canPartition(self, nums: list[int]) -> bool:
        total_sum = sum(nums)

        if total_sum % 2 != 0:
            return False

        return self.isSubsetSum(nums, total_sum // 2)
