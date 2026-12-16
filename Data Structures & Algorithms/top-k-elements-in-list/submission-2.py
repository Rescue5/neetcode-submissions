from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}
        freq = defaultdict(list)
        res = []

        for num in nums:
            seen[num] = seen.get(num, 0) + 1
        
        for key, value in seen.items():
            freq[value].append(key)

        for i in range(len(nums), 0, -1):
            if i not in freq:
                continue
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res
