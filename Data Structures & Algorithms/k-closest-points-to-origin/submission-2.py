import heapq
from typing import List

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        temp = {}
        for point in points:
            dist = point[0]**2 + point[1]**2
            if dist in temp:
                temp[dist].append(point)
            else:
                temp[dist] = [point]

        hp = list(temp.keys())
        heapq.heapify(hp)

        res = []
        for i in range(k):
            if not hp:
                break
            d = heapq.heappop(hp)
            res.extend(temp[d])
        return res[:k]
