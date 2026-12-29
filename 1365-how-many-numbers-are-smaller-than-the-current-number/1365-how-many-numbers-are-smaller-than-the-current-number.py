class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        op = []
        for i in nums:
            total = 0
            num = i
            for j in range(len(nums)):
                if nums[j] < num:
                    total += 1
            op.append(total)
        return op
