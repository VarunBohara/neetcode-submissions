class MedianFinder:

    def __init__(self):
        self.stream = []

    def addNum(self, num: int) -> None:
        self.stream.append(num)

    def findMedian(self) -> float:
        self.stream.sort()
        n = len(self.stream)

        if n % 2 == 1:
            return float(self.stream[n // 2])
        else:
            mid = n // 2
            a, b = self.stream[mid - 1], self.stream[mid]
            return (a + b) / 2
