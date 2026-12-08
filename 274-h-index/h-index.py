class Solution:
    def hIndex(self, citations: list[int]) -> int:
        citations.sort(reverse = True)

        res = 0
        for i in range(len(citations)):
            if citations[i] > i:
                res += 1
            else:
                break
        
        return res