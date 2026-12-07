class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for j,num in enumerate(nums):
            need = target - num
            if need in seen:
                i = seen[need]
                return [i,j]
            seen[num] = j
