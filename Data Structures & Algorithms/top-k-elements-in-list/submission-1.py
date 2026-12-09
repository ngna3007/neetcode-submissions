class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        ordered = sorted(freq.items(), key=lambda pair: pair[1], reverse=True)

        matches = []
        for num, count in ordered[:k]:
            matches.append(num)

        return matches