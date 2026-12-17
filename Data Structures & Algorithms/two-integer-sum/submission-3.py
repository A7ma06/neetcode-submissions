class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        MAP = {}
        for i,n in enumerate(nums):
            if (target - n) in MAP:
                return[MAP[target - n],i]
            else :
                MAP[n] = i
        