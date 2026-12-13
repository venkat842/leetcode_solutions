class Solution:
    def sortSentence(self, s: str) -> str:
        s = s.split()
        op = [''] * len(s)
        for i in s:
            num = int(i[-1]) - 1
            op[num] = i[:-1]
        return ' '.join(op)
        