class Solution:
    def compare(self, triplet, target):
        a, b, c = triplet
        d, e, f = target
        return [x > y for x, y in zip((a,b,c), (d,e,f))]

    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        new = []
        for triplet in triplets:
            result = self.compare(triplet, target)
            if any(result):
                continue
            new.append(triplet)

        hp0, hp1, hp2 = [], [], []
        final = [0]*3
        for a, b, c in new:
            heapq.heappush_max(hp0, a)
            heapq.heappush_max(hp1, b)
            heapq.heappush_max(hp2, c)
            if hp0[0] == target[0]:
                final[0] = 1
            if hp1[0] == target[1]:
                final[1] = 1
            if hp2[0] == target[2]:
                final[2] = 1
            
            if all(final):
                return True
        return False

