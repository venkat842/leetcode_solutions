class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        for i in nums:
            num = str(i)
            if int(num[::-1]) not in nums:
                return i
        return -1
