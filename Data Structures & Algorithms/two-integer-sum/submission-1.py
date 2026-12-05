class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hmap = {}
        for idx, x in enumerate(nums):
            diff = target - x
            if diff in hmap.keys() and idx != hmap[diff]:
                return sorted([idx, hmap[diff]])
            else:
                hmap[x] = idx



