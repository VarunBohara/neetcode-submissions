class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        ans, currSum = nums[0], 0
        for num in nums:
            if currSum < 0:
                currSum = 0
            currSum += num
            ans = max(ans, currSum)
        return ans