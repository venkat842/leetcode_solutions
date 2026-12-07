class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        s = s.split()
        op = ""
        for i in range(k):
            op += s[i] + " "
        return op[:len(op)-1]