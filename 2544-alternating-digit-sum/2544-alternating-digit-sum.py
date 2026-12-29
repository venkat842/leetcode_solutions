class Solution:
    def alternateDigitSum(self, n: int) -> int:
        even = 0
        odd = 0
        num = str(n)
        for i in range(len(num)):
            if i % 2 == 0:
                even += int(num[i])
            else:
                odd += int(num[i])
        return even - odd