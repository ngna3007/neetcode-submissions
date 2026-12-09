class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        partner = {}

        for i, n in enumerate(nums):
            diff = target - n
            if diff in partner:
                return [partner[diff], i]
            partner[n] = i

