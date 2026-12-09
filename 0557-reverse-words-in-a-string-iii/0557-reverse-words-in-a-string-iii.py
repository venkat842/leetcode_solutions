class Solution:
    def reverseWords(self, s: str) -> str:
        s = s.split()
        op = ''
        for i in s:
            op += i[::-1] + ' '
        return op[:len(op)-1]