class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        if len(nums) == 1:
            return 1

        uniq = set(nums)
        seq_start = []

        for num in nums:
            if num+1 in uniq and num-1 not in uniq:
                seq_start.append(num)
            
        length = 1

        for start in seq_start:
            counter = 1
            while start+1 in uniq:
                counter+=1
                start+=1
            if counter > length:
                length = counter
        
        return length