class Solution:
    def getSneakyNumbers(self, nums: List[int]) -> List[int]:
        count = {}
        op = []
        for i in nums:
            count[i] = count.get(i,0) + 1
        for i in count:
            if count[i] > 1:
                op.append(i)
        return op