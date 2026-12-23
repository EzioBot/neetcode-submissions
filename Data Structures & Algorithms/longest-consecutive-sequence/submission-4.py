class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        if len(nums) <1: 
            return 0

        num_set = set(nums) 
        max_l = 1
        for num in num_set: 
            if (num - 1) not in num_set: 
                current = num 
                l = 1 
                while (current + 1) in num_set:
                    current += 1  
                    l += 1 
                    max_l = max(l, max_l)
        return max_l 

