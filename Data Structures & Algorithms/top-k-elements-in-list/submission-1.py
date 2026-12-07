class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqs = {}
        for n in nums:
            if n in freqs.keys():
                freqs[n] +=1
            else:
                freqs[n] = 1

        num_buckets = len(nums)
        buckets = [[] for _ in range(num_buckets+1)]

        for num, f in freqs.items():
            buckets[f].append(num)

        res = []
        for f in range(num_buckets, 0, -1):
            for num in buckets[f]:
                res.append(num)
                if len(res) == k:
                    return res
        
        return res