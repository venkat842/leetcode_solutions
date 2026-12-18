class Solution:
    def repeatedCharacter(self, s: str) -> str:
        cha = set()
        for i in s:
            if i in cha:
                return i
            cha.add(i)