class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        self.stones = sorted(stones)
        while len(self.stones) > 1:
            first = self.stones.pop()      
            second = self.stones.pop()     
            if first != second:
                new_stone = abs(first - second)
                ind = self.mid_index(new_stone)
                self.stones.insert(ind, new_stone)

        return self.stones[0] if self.stones else 0

    def mid_index(self, val):
        left, right = 0, len(self.stones) - 1
        while left <= right:
            mid = (left + right) // 2
            if self.stones[mid] == val:
                return mid
            elif self.stones[mid] < val:
                left = mid + 1
            else:
                right = mid - 1
        return left
