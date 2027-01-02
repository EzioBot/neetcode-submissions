class Solution:
    def trap(self, height: List[int]) -> int:
        h = height
        left = 0 
        right = len(h) - 1 

        l_max = 0 
        r_max = 0 
        water = 0 

        while left < right: 
            if h[left] < h[right]: 
                if h[left] > l_max: 
                    l_max = h[left]
                else: 
                    water += l_max - h[left] 
                left += 1 
            else: 
                
                if h[right] >= r_max: 
                    r_max = h[right]
                else: 
                    water += r_max - h[right] 
                right -= 1 
        return water  

        # Time:  O(n) 
        # Space: O(1)