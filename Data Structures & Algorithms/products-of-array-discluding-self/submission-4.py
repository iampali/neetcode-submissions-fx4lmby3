class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        output = [1] * n
        ## Prefix
        prefix = 1
        for i in range(1, n):
            output[i] = prefix * nums[i-1]
            prefix = output[i]

        ##postfix
        postfix = 1
        for i in range(n-2, -1, -1):
            postfix = nums[i+1] * postfix
            output[i] = output[i] * postfix
        
        return output

 
            
        
