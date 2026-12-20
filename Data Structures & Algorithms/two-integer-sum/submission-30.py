class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
       di = {}
       for idx, i in enumerate(nums):
        j = target - i
        if j in di:
            return [di[j],idx]
        di[i] = idx

