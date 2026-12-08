class Solution:
    def hIndex(self, citations: list[int]) -> int:
        citations.sort()

        res = 0
        h = 1
        for i in range(len(citations) - 1, -1, -1):
            if citations[i] >= h:
                res = h
                h += 1
            else:
                break
        
        return res