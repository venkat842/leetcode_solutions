class Solution:
    def repeatedNTimes(self, nums: list[int]) -> int:
        n = len(nums) // 2
        count = {}
        for i in nums:
            count[i] = count.get(i,0) + 1
        for i in count:
            if count[i] == n:
                return i