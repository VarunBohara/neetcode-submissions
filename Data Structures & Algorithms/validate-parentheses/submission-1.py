class Solution:
    def isValid(self, s: str) -> bool:
        if not s:
            return False
        stack = []
        d = {'(':')', '{':'}', '[':']'}
        for i, a in enumerate(s):
            if a in d.keys():
                stack.append(a)
            else:

                if stack and d[stack[-1]] == a:
                    stack.pop()
                else:
                    return False
        return True if not stack else False