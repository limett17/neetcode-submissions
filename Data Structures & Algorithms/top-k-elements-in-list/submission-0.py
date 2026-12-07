class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if len(nums)==0 or len(nums) == 1:
            return nums

        final = []
        freqs = {}
        for n in nums:
            if str(n) in freqs.keys():
                freqs[str(n)] +=1
            else:
                freqs[str(n)] = 1

        num_buckets = len(nums)
        buckets = [[] for _ in range(num_buckets)]

        for num in freqs.keys():
            idx = freqs[num]
            if idx >= num_buckets:
                idx = num_buckets - 1
            buckets[idx].append(int(num))

        for i in range(num_buckets):
            buckets[i].sort()

        for i in range(num_buckets):
            for j in range(len(buckets[i])):
                final.append(buckets[i][j])
        
        return final[-k::1]