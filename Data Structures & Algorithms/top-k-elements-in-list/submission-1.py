class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = defaultdict(int)
        for i, n in enumerate(nums):
            seen[n] += 1

        out = []
        for i in range(k):
            best = max(seen.items(), key = lambda item: item[1])[0]
            out.append(best)
            seen.pop(best)
        return out