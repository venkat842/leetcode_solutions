class Solution:
    def minElement(self, nums: List[int]) -> int:
        op = []
        for i in nums:
            num = str(i)
            total = 0
            for j in num:
                total += int(j)
            op.append(total)
        return min(op)