
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for num in tokens:
            if num.lstrip('-').isdigit():
                stack.append(int(num))

            elif num == '+':
                a = stack.pop()
                b = stack.pop()
                stack.append(a + b)

            elif num == '-':
                a = stack.pop()
                b = stack.pop()
                stack.append(b - a)

            elif num == '*':
                a = stack.pop()
                b = stack.pop()
                stack.append(a * b)

            elif num == '/':
                a = stack.pop()
                b = stack.pop()
                stack.append(int(b / a))

        return stack[0]

        # Time: O(n) 
        # Space: O(n)
