class Solution:
    def isValid(self, s: str) -> bool:
        
        stack = []
        dic = {'(': ')', '{': '}', '[': ']'}

        open_ = '([{'
        close_ = '}])'

        for i in s:
            if i in open_:
                stack.append(i)

            elif i in close_:
                if not stack:
                    return False

                if dic[stack[-1]] == i:
                    stack.pop()
                else:
                    return False
        if len(stack) > 0: 
            return False
        return True 