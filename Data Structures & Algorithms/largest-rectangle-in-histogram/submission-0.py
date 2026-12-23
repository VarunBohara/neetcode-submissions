class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        n = len(heights)
        max_Area = 0
        for i, a in enumerate(heights):
            start = i
            while stack and stack[-1][1]>a:
                r,h = stack.pop()
                max_Area = max((i-r)*h, max_Area)
                start = r
            stack.append((start,a))
        while stack:
            r, a = stack.pop()
            max_Area = max((n-r)*a, max_Area)
        return max_Area
