class Solution:
    def secondHighest(self, s: str) -> int:
        nums = []
        for i in s:
            if i.isdigit():
                if int(i) not in nums:
                   nums.append(int(i))
        op = sorted(nums)
        if len(nums) > 1:
            return op[-2]
        else:
            return -1
