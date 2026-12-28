class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        my_map = {}
        for i,n in enumerate(nums):
            rem = target - n
            if rem in my_map:
                return[my_map[rem],i]
            my_map[n] = i