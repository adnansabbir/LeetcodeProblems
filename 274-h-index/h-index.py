class Solution:
    def hIndex(self, citations: list[int]) -> int:
        def isHIndexValid(h):
            return sum(1 for c in citations if c >= h) >= h

        ma, mi = min(max(citations), len(citations)), min(min(citations), len(citations))
        res = 0
        while ma >= mi:
            mid = (ma + mi) // 2

            if isHIndexValid(mid):
                res = mid
                mi = mid + 1
            else:
                ma = mid - 1
        # print(isHIndexValid(4))
        return res
        