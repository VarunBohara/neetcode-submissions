class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        for i in range(len(intervals)):
            curr_start = intervals[i][0]
            curr_end = intervals[i][1]
            if curr_end < newInterval[0]:
                res.append([curr_start,curr_end])
            elif newInterval[1] < curr_start:
                res.append(newInterval)
                return res + intervals[i:]
            else:
                newInterval[0] = min(newInterval[0], curr_start)
                newInterval[1] = max(newInterval[1], curr_end)

        res.append(newInterval)
        return res