class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        #use of stack 
        # pop the rectangle with the max height but we will keep the index since it can create another rectangle 

        n = len(heights) 
        stack = [] 
        max_area = 0 

        for i, height in enumerate(heights): 
            start = i 
            while stack and height < stack[-1][0]: 
                h, j = stack.pop() 
                width = i - j 
                area = h * width
                max_area = max(max_area, area) 
                start = j 
            stack.append((height, start)) 
        while stack: 
            h, j = stack.pop() 
            w = n - j 
            max_area = max(max_area, h*w) 

        return max_area 

        # Time: O(n) 
        # Space: O(n) 
