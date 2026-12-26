class Solution:
    def luckyNumbers(self, matrix: list[list[int]]) -> list[int]:
        row = len(matrix)
        column = len(matrix[0])
        row_min = []
        for i in matrix:
            row_min.append(min(i))
        col_max = []
        for i in range(column):
            col = []
            for j in range(row):
                col.append(matrix[j][i])
            col_max.append(max(col))
        for num in row_min:
            if num in col_max:
                return [num]
        return []