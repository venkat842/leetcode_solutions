class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        if ch not in word:
            return word
        else:
            num = word.index(ch)
            rev = word[:num+1][::-1]
            return rev + word[num+1:]