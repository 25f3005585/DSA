from bisect import bisect_left
class Solution:
    def minimumDifference(self, nums):
        n = len(nums) // 2
        total = sum(nums)

        left = [[] for _ in range(n + 1)]
        right = [[] for _ in range(n + 1)]

        for mask in range(1 << n):
            lsum = 0
            rsum = 0
            lcount = 0
            rcount = 0

            for i in range(n):
                if mask & (1 << i):
                    lsum += nums[i]
                    rsum += nums[i + n]
                    lcount += 1
                    rcount += 1

            left[lcount].append(lsum)
            right[rcount].append(rsum)

        for bucket in right:
            bucket.sort()

        ans = float("inf")
        target = total / 2

        for count in range(n + 1):

            required = n - count

            for lsum in left[count]:

                arr = right[required]

                idx = bisect_left(arr, target - lsum)

                if idx < len(arr):
                    ans = min(ans, abs(total - 2 * (lsum + arr[idx])))

                if idx > 0:
                    ans = min(ans, abs(total - 2 * (lsum + arr[idx - 1])))

        return ans
