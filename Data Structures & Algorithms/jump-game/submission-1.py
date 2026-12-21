class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        goal = n - 1
        i = n - 2
        while i >= 0:
            if nums[i] + i >= goal:
                goal = i
            i-=1
            if goal == 0:
                return True
        if goal == 0:
            return True
        return False
