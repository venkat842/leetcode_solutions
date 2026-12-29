class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        element_sum = sum(nums)
        digit_sum = 0
        for i in nums:
            num = str(i)
            for j in num:
                digit_sum += int(j)
        return abs(element_sum - digit_sum)