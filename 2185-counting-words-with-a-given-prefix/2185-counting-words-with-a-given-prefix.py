class Solution:
    def prefixCount(self, words: list[str], pref: str) -> int:
        size = len(pref)
        count = 0
        for i in words:
            if i[:size] == pref:
                count += 1 
        return count