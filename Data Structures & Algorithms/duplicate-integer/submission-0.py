class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        n = [] 
        for i in range(len(nums)): 
            if nums[i] not in n: 
                n.append(nums[i]) 
            else: 
                return True 
            
        return False