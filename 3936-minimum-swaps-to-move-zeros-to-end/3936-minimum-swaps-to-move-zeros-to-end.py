class Solution:

  def minimumSwaps(self, nums: list[int]) -> int:
    c = 0
    left, right = 0, len(nums) - 1

    while left < right:
      if nums[left] != 0:
        left += 1
      elif nums[right] == 0:
        right -= 1
      else:
        nums[left], nums[right] = nums[right], nums[left]
        
        left += 1
        right -= 1
        c += 1

    return c
