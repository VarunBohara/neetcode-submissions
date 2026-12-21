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
        left, right = 0, len(self.stream) - 1
        while left<=right:
            mid = (left + right)//2
            if self.stream[mid] == val:
                return mid
            elif self.stream[mid]<val:
                left = mid + 1
            else:
                right = mid - 1
        return left
        
