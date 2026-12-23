class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        combined_list = list(zip(position, speed))
        combined_list.sort(key = lambda x: x[0], reverse = True)
        time = [(target-a)/b for a, b in combined_list]
        stack = []
        for i in time:
            if stack and i<=stack[-1]:
                continue
            stack.append(i)
        return len(stack)