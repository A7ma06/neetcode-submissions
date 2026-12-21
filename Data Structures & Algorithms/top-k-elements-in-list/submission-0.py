class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for n in range(len(nums)+1)]
        freq = (Counter(nums))
        results = []
        for num, count in freq.items():
            buckets[count].append(num)
        for i in range(len(buckets)-1,0,-1):
            for num in buckets[i]:
                results.append(num)
                if len(results) == k:
                    return results