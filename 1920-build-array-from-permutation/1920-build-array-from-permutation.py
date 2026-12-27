class Solution:
    def buildArray(self, nums: list[int]) -> list[int]:
        original = nums.copy()
        for i in range(len(nums)):
            nums[i] = original[original[i]]
        return nums