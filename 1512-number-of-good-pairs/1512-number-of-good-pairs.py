class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        count = {}
        pairs = 0
        for i in nums:
            if i in count:
                pairs += count[i]
                count[i] += 1
            else:
                count[i] = 1
        return pairs
