class Solution:
    def pivotArray(self, nums: list[int], pivot: int) -> list[int]:
        left = []
        right = []
        pi = []
        for i in nums:
            if i < pivot:
                left.append(i)
            elif i == pivot:
                pi.append(i)
            else:
                right.append(i)
        return left + pi + right