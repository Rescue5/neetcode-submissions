class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        
        for i, num in enumerate(nums):
            diff = target - num
            if str(diff) in seen:
                return [seen[f'{diff}'], i]
            seen[f'{num}'] = i