class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        people = {}
        height = sorted(heights,reverse=True)
        op = []
        for i in range(len(heights)):
            people[heights[i]] = i
        for i in height:
            req = people[i]
            op.append(names[req])
        return op

