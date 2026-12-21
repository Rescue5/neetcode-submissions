class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        forward = {}
        backward = {}
        lenght = len(nums)

        forward[0] = 1
        backward[lenght-1] = 1
        res = []

        for i in range (1, len(nums)):
            forward[i] = forward[i-1] * nums[i-1]
        
        for i in range (lenght-2, -1, -1):
            backward[i] = backward[i+1] * nums[i+1]
        
        for i in range (len(nums)):
            res.append(forward[i]*backward[i])
        
        return res