class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        ordered = sorted(freq, key=lambda x: freq[x], reverse=True)
        return ordered[:k]


        