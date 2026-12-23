class Solution:
    def findDegrees(self, matrix: list[list[int]]) -> list[int]:
        op = []
        for i in matrix:
            op.append(sum(i))
        return op