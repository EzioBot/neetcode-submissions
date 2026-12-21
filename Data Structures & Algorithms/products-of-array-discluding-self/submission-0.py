class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        left = [] 
        right = [] 
        total = 1 
        answer = []

        left.append(total)
        for i in range(len(nums)-1): 
            total = total * nums[i] 
            left.append(total)
        total = 1 
        for i in range(len(nums)-1,0,-1): 
            total = total * nums[i] 
            right.append(total)
        right.reverse()
        right.append(1)
        # print(right)
        total = 1 
        for i in range(len(nums)):
            total = left[i] * right[i]
            answer.append(total)
        # print(answer)
        return answer