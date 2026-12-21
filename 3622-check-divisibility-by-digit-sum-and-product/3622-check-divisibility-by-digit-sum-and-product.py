class Solution:
    def checkDivisibility(self, n: int) -> bool:
        total = 0
        product = 1
        for i in str(n):
            total += int(i)
            product *= int(i)
        total += product
        return n % total == 0