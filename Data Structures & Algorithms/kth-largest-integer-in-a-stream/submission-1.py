class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.stream = nums
        self.k = k
        self.stream.sort()
        

    def add(self, val: int) -> int:
        idx = self.findIndex(val)
        self.stream.insert(idx, val)
        return self.stream[-self.k]

    def findIndex(self, val):
        l, r = 0, len(self.stream) - 1
        while l<=r:
            m = (l + r)//2
            if self.stream[m] == val:
                return m
            elif self.stream[m]<val:
                l = m + 1
            else:
                r = m - 1
        return l
