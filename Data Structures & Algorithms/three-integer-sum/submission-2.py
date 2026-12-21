class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        res = []
        for i, a in enumerate(nums):
            target = 0 - a
            if i>0 and a==nums[i-1]:
                continue
            l = i + 1
            r = len(nums)-1

            while (l<r):
                s = nums[l] + nums[r]
                if(s > target):
                    r -=1
                elif(s < target):
                    l+=1
                else:
                    res.append([nums[i],nums[l],nums[r]])
                    l+=1
                    r-=1
                    while nums[l] == nums[l-1] and l<r:
                        l+=1
        return res
        

