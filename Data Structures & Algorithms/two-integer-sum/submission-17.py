class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        i = 0
        for idx,i in enumerate(nums):
            j = target - i
            if j in nums[idx+1:]:
                return [idx,nums.index(j,idx+1)]
            

        