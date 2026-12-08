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
        def isHIndexValid(h):
            return sum(1 for c in citations if c >= h) >= h

        ma, mi = 1000, 0
        res = 0
        while ma >= mi:
            mid = (ma + mi) // 2

            if isHIndexValid(mid):
                res = mid
                mi = mid + 1
            else:
                ma = mid - 1
        return res
        