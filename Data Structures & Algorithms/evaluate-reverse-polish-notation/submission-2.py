class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        signs = ["+","-","*",'/']
        for i, a in enumerate(tokens):
            if a not in signs:
                stack.append(a)
            else:
                val1 = int(stack.pop())
                val2 = int(stack.pop())
                if a == "+":
                    stack.append(val1+val2)
                if a == "-":
                    stack.append(-val1+val2)
                if a == "*":
                    stack.append(val1*val2)
                if a == "/":
                    stack.append(val2/val1)
        if stack:
            return int(stack.pop())
