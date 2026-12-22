class Solution:
    def recoverOrder(self, order: List[int], friends: List[int]) -> List[int]:
        op = []
        for i in order:
            if i in friends:
                op.append(i)
        return op