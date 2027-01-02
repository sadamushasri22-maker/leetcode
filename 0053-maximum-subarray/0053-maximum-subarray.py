class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        cur_max=nums[0]
        total_max=nums[0]
        for i in range(1,len(nums)):
            cur_max=max(cur_max+nums[i],nums[i])
            total_max=max(total_max,cur_max)
        return total_max
        