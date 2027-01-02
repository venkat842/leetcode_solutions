class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        op = []
        count = 0
        for i in nums:
            if i == 1:
                count += 1
            else:
                op.append(count)
                count = 0
        op.append(count)
        return max(op)