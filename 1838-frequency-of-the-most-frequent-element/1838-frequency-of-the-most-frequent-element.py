class Solution:
    def maxFrequency(self, nums: list[int], k: int) -> int:
        nums.sort()

        l = 0
        r = 0
        maxLen = 0
        n = len(nums)
        total = 0

        while r < n:
            total += nums[r]

            while nums[r] * (r - l + 1) > total + k:
                total -= nums[l]
                l+=1
            
            maxLen = max(maxLen, r-l+1)
            r+=1
        
        return maxLen
        