class Solution:
    def checkValidString(self, s: str) -> bool:
        left_stack = []
        st_stack = []

        for idx, char in enumerate(s):
            if char == '(':
                left_stack.append(idx)
            elif char == '*':
                st_stack.append(idx)
            else:
                if left_stack:
                    left_stack.pop()
                elif st_stack:
                    st_stack.pop()
                else:
                    return False
        
        while left_stack and st_stack:
            if left_stack[-1] > st_stack[-1]:
                return False
            left_stack.pop()
            st_stack.pop()
        return not left_stack
        