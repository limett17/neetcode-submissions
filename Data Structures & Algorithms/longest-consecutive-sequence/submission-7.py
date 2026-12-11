class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        numset = set(nums)

        res = 0

        for n in numset:
            if n+1 in numset:
                continue
            cur, count = n, 0
            while cur in numset:
                cur -= 1
                count += 1
            res = max(res, count)

        return res