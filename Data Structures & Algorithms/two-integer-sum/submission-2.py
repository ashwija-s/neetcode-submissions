class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        Map = {} #value: index
        for k, v in enumerate(nums):
            diff = target - v
            if diff in Map:
                return [Map[diff],k]
            Map[v] = k
        return

        


