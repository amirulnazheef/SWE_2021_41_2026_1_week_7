from typing import List

def twoSum(nums: List[int], target: int) -> List[int]:
  seen = {}
  for i, num in enumerate(nums):
    other = target - num
    if other in seen:
      return [seen[other], i]
    seen[num] = i
  return

# nums = [2,7,11,15], target = 9
print(twoSum([2, 7, 11, 15], 9))

# nums = [3,2,4], target = 6
print(twoSum([3, 2, 4], 6))