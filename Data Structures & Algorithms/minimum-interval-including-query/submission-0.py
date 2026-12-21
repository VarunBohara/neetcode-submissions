class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        import heapq
        intervals.sort()
        qs = sorted((q, i) for i, q in enumerate(queries))
        res = [-1] * len(queries)
        hp = []
        i = 0
        n = len(intervals)

        for q, idx in qs:
            while i < n and intervals[i][0] <= q:
                l, r = intervals[i]
                heapq.heappush(hp, (r - l + 1, r))
                i += 1
            while hp and hp[0][1] < q:
                heapq.heappop(hp)
            if hp:
                res[idx] = hp[0][0]

        return res
