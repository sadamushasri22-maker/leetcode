class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        left=0
        right=len(nums)-1
        ans=[0]*len(nums)
        k=len(nums)-1
        while left<=right:
            p1=nums[left]*nums[left]
            p2=nums[right]*nums[right]
            if p1>p2:
                ans[k]=p1
                k-=1
                left+=1
                
            else:
                ans[k]=p2
                k-=1
                right-=1
        return ans

        