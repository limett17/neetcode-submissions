class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        output = []
        nums.sort()
        target = -10e5 - 1

        for i in range(len(nums)):
            if -nums[i] == target:
                continue
            target = - nums[i]
            left = i+1
            right = len(nums) - 1
            while left < right:
                if nums[left] + nums [right] < target:
                    left +=1
                elif nums[left] + nums[right] > target:
                    right -=1  
                else:
                    output.append([nums[left], nums[right], -target])
                    left +=1
                    right -=1
                    while nums[left] == nums[left - 1] and left < right:
                        left +=1
        return output