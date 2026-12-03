class Solution:
    def arrayStringsAreEqual(self, word1: list[str], word2: list[str]) -> bool:
        a = ''
        b = ''
        for i in word1:
            a += i
        for j in word2:
            b += j
        return a == b