class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        sort_nums = list(sorted(set(nums)))
        print(sort_nums)
        curr_streak = 1
        max_streak = 1
        prev = sort_nums[0]
        for i in range(1, len(sort_nums)):
            if sort_nums[i] == prev + 1:
                curr_streak +=1
                if curr_streak > max_streak:
                    max_streak = curr_streak
            else:
                curr_streak = 1
            prev = sort_nums[i]
        return max_streak