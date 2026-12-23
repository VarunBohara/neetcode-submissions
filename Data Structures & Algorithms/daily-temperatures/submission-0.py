class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0]*len(temperatures)
        stack = []
        for i, a in enumerate(temperatures):
            if stack:
                while stack and stack[-1][1] < a:
                    x_index, y_value  = stack.pop()
                    res[x_index] = i - x_index

            stack.append((i,a))

        return res



