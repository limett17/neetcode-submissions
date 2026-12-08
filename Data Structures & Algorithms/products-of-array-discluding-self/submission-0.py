import math
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        final_arr = [math.prod(nums)]*len(nums)
        for i in range(len(nums)):
            if nums[i] != 0:
                final_arr[i] = int(final_arr[i] / nums[i])
            else:
                arr = nums.copy()
                del arr[i]
                final_arr[i] = math.prod(arr)
        return final_arr
            