class Solution:
    def convertDateToBinary(self, date: str) -> str:
        dates = date.split("-")
        binary = ""
        for i in dates:
            a = bin(int(i))
            binary += a[2:] + '-'
        return binary[:len(binary)-1]

