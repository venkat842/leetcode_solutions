class Solution:
    def concatWithReverse(self, nums: list[int]) -> list[int]:
        ans = nums.copy()
        for i in range(1,len(nums)+1):
            a = len(nums) - i
            ans.append(nums[a])
        return ans
        #return nums + nums[::-1]