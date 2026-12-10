class Solution:
    def replaceDigits(self, s: str) -> str:
        alpha = "abcdefghijklmnopqrstuvwxyz"
        chars = list(s)
        for i in range(len(chars)):
            if chars[i].isdigit():
                req = alpha.index(chars[i - 1])
                chars[i] = alpha[req + int(chars[i])]
        return "".join(chars)